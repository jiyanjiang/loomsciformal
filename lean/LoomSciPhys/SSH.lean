import Mathlib.Data.Complex.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Hermitian
import Mathlib.Tactic

/-!
# SSH open chain (four sites)

The four-site open SSH chain with alternating hoppings `v`, `w`, `v`:

`H = v (|0><1| + |1><0|) + w (|1><2| + |2><1|) + v (|2><3| + |3><2|)`.

This is a single-particle matrix model. It deliberately excludes Fock space,
CAR, the thermodynamic limit, winding number, and bulk-boundary correspondence.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 800000
set_option linter.unnecessarySeqFocus false
set_option linter.unusedTactic false
set_option linter.unreachableTactic false
set_option linter.unusedVariables false

/-- Four-dimensional single-particle SSH state space. -/
abbrev SSHState := Fin 4 → ℂ

/-- Four-site open SSH Hamiltonian with hoppings `v`, `w`, `v`. -/
def sshHamiltonian (v w : ℂ) : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = 0 ∧ j = 1 then v
    else if i = 1 ∧ j = 0 then v
    else if i = 1 ∧ j = 2 then w
    else if i = 2 ∧ j = 1 then w
    else if i = 2 ∧ j = 3 then v
    else if i = 3 ∧ j = 2 then v
    else 0

/-- Chiral operator `diag(1, -1, 1, -1)` for the four-site chain. -/
def sshChiral : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = j then
      if i = 0 ∨ i = 2 then (1 : ℂ) else (-1 : ℂ)
    else 0

/-- Left edge state. -/
def sshLeftZero : SSHState := Pi.single 0 1

/-- Right edge state. -/
def sshRightZero : SSHState := Pi.single 3 1

/-- `thm-ssh-hamiltonian-hermitian`: for real hoppings, the four-site SSH
Hamiltonian is Hermitian. -/
theorem ssh_hamiltonian_hermitian (v w : ℝ) :
    (sshHamiltonian (v : ℂ) (w : ℂ)).IsHermitian := by
  rw [Matrix.IsHermitian.ext_iff]
  intro i j
  fin_cases i <;> fin_cases j <;> simp [sshHamiltonian, Matrix.of_apply]

/-- `thm-ssh-chiral-symmetry`: conjugation by the chiral operator changes the
sign of the Hamiltonian. -/
theorem ssh_chiral_symmetry (v w : ℂ) :
    sshChiral * sshHamiltonian v w * sshChiral = -sshHamiltonian v w := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sshChiral, sshHamiltonian, Matrix.mul_apply, Fin.sum_univ_four,
      Matrix.of_apply]

/-- The chiral operator squares to the identity. -/
theorem ssh_chiral_square : sshChiral * sshChiral = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sshChiral, Matrix.mul_apply, Fin.sum_univ_four, Matrix.of_apply]

/-- The Hamiltonian anticommutes with the chiral operator. -/
theorem ssh_chiral_commute (v w : ℂ) :
    sshHamiltonian v w * sshChiral = -(sshChiral * sshHamiltonian v w) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sshChiral, sshHamiltonian, Matrix.mul_apply, Fin.sum_univ_four,
      Matrix.of_apply]

/-- `thm-ssh-spectrum-symmetric`: if `E` is an eigenvalue with eigenvector
`ψ`, then `-E` is an eigenvalue with eigenvector `Γψ`. -/
theorem ssh_spectrum_symmetric (v w E : ℂ) (ψ : SSHState)
    (h : sshHamiltonian v w *ᵥ ψ = E • ψ) :
    sshHamiltonian v w *ᵥ (sshChiral *ᵥ ψ) = (-E) • (sshChiral *ᵥ ψ) := by
  calc
    sshHamiltonian v w *ᵥ (sshChiral *ᵥ ψ)
        = (sshHamiltonian v w * sshChiral) *ᵥ ψ := by
          rw [Matrix.mulVec_mulVec]
    _ = (-(sshChiral * sshHamiltonian v w)).mulVec ψ := by
          rw [ssh_chiral_commute]
    _ = -((sshChiral * sshHamiltonian v w).mulVec ψ) :=
          Matrix.neg_mulVec ψ _
    _ = -(sshChiral *ᵥ (sshHamiltonian v w *ᵥ ψ)) := by
          rw [Matrix.mulVec_mulVec]
    _ = -(sshChiral *ᵥ (E • ψ)) := by rw [h]
    _ = (-E) • (sshChiral *ᵥ ψ) := by
          rw [Matrix.mulVec_smul, neg_smul]

/-- `thm-ssh-zero-modes`: with `v = 0`, the left edge state is a zero mode. -/
theorem ssh_zero_mode_left (w : ℂ) :
    sshHamiltonian 0 w *ᵥ sshLeftZero = 0 := by
  ext i <;> fin_cases i <;>
    simp [sshHamiltonian, sshLeftZero, Matrix.mulVec, Matrix.dotProduct,
      Fin.sum_univ_four, Matrix.of_apply]

/-- `thm-ssh-zero-modes`: with `v = 0`, the right edge state is a zero mode. -/
theorem ssh_zero_mode_right (w : ℂ) :
    sshHamiltonian 0 w *ᵥ sshRightZero = 0 := by
  ext i <;> fin_cases i <;>
    simp [sshHamiltonian, sshRightZero, Matrix.mulVec, Matrix.dotProduct,
      Fin.sum_univ_four, Matrix.of_apply]

/-- `thm-ssh-no-zero-modes`: for `v ≠ 0`, the four-site open chain has no
nonzero zero mode. -/
theorem ssh_no_zero_mode (v w : ℂ) (hv : v ≠ 0) (_hw : w ≠ 0)
    (ψ : SSHState) (h : sshHamiltonian v w *ᵥ ψ = 0) : ψ = 0 := by
  have h0 : v * ψ 1 = 0 := by
    have := congr_fun h 0
    simpa [sshHamiltonian, Matrix.of_apply, Matrix.mulVec, Matrix.dotProduct,
      Fin.sum_univ_four] using this
  have h1 : v * ψ 0 + w * ψ 2 = 0 := by
    have := congr_fun h 1
    simpa [sshHamiltonian, Matrix.of_apply, Matrix.mulVec, Matrix.dotProduct,
      Fin.sum_univ_four] using this
  have h2 : w * ψ 1 + v * ψ 3 = 0 := by
    have := congr_fun h 2
    simpa [sshHamiltonian, Matrix.of_apply, Matrix.mulVec, Matrix.dotProduct,
      Fin.sum_univ_four] using this
  have h3 : v * ψ 2 = 0 := by
    have := congr_fun h 3
    simpa [sshHamiltonian, Matrix.of_apply, Matrix.mulVec, Matrix.dotProduct,
      Fin.sum_univ_four] using this
  have p1 : ψ 1 = 0 := (mul_eq_zero.mp h0).resolve_left hv
  have p2 : ψ 2 = 0 := (mul_eq_zero.mp h3).resolve_left hv
  have p0 : ψ 0 = 0 := by
    have : v * ψ 0 = 0 := by simpa [p2] using h1
    exact (mul_eq_zero.mp this).resolve_left hv
  have p3 : ψ 3 = 0 := by
    have : v * ψ 3 = 0 := by simpa [p1] using h2
    exact (mul_eq_zero.mp this).resolve_left hv
  ext i <;> fin_cases i <;> simp [p0, p1, p2, p3]

end LoomSciPhys
