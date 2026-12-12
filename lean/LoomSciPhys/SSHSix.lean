import LoomSciPhys.SSHSpectrum

/-!
# Six-site open SSH chain

This file extends the four-site SSH construction to the six-site open chain

`v, w, v, w, v`.

It defines the single-particle Hamiltonian, the chiral operator
`diag(1,-1,1,-1,1,-1)`, the Fock lift, and proves the one-particle-sector
equivalence, the edge zero modes at `v = 0`, particle-number conservation,
Hermiticity for real hoppings, and the `k`-particle sector dimensions.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false
set_option linter.unnecessarySeqFocus false

/-- Explicit sum over `Fin 6`. -/
lemma sum_univ_six {α : Type*} [AddCommMonoid α] (f : Fin 6 → α) :
    (∑ i, f i) = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 := by
  simp [Fin.sum_univ_succ]
  change f 0 + (f 1 + (f 2 + (f 3 + (f 4 + f 5)))) =
    f 0 + f 1 + f 2 + f 3 + f 4 + f 5
  abel

/-- Six-site open SSH Hamiltonian with hoppings `v,w,v,w,v`. -/
def sshSixHamiltonian (v w : ℂ) : Matrix (Fin 6) (Fin 6) ℂ :=
  Matrix.of fun i j =>
    if i = 0 ∧ j = 1 then v
    else if i = 1 ∧ j = 0 then v
    else if i = 1 ∧ j = 2 then w
    else if i = 2 ∧ j = 1 then w
    else if i = 2 ∧ j = 3 then v
    else if i = 3 ∧ j = 2 then v
    else if i = 3 ∧ j = 4 then w
    else if i = 4 ∧ j = 3 then w
    else if i = 4 ∧ j = 5 then v
    else if i = 5 ∧ j = 4 then v
    else 0

/-- Six-site chiral operator `diag(1,-1,1,-1,1,-1)`. -/
def sshSixChiral : Matrix (Fin 6) (Fin 6) ℂ :=
  Matrix.of fun i j =>
    if i = j then
      if i = 0 ∨ i = 2 ∨ i = 4 then (1 : ℂ) else (-1 : ℂ)
    else 0

/-- `thm-ssh-six-hamiltonian-hermitian`: the six-site SSH Hamiltonian is
Hermitian for real hoppings. -/
theorem sshSix_hamiltonian_hermitian (v w : ℝ) :
    (sshSixHamiltonian (v : ℂ) (w : ℂ)).IsHermitian := by
  rw [Matrix.IsHermitian.ext_iff]
  intro i j
  fin_cases i <;> fin_cases j <;>
    simp [sshSixHamiltonian, Matrix.of_apply]

/-- `thm-ssh-six-chiral-symmetry`: conjugation by the six-site chiral
operator changes the sign of the Hamiltonian. -/
theorem sshSix_chiral_symmetry (v w : ℂ) :
    sshSixChiral * sshSixHamiltonian v w * sshSixChiral =
      -sshSixHamiltonian v w := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sshSixChiral, sshSixHamiltonian, Matrix.mul_apply, sum_univ_six,
      Matrix.of_apply]

/-- Left edge zero mode at `v = 0`. -/
lemma sshSix_zero_mode_left (w : ℂ) :
    sshSixHamiltonian 0 w *ᵥ Pi.single (0 : Fin 6) 1 = 0 := by
  ext i <;> fin_cases i <;>
    simp [sshSixHamiltonian, Matrix.mulVec, Matrix.dotProduct, sum_univ_six,
      Matrix.of_apply]

/-- Right edge zero mode at `v = 0`. -/
lemma sshSix_zero_mode_right (w : ℂ) :
    sshSixHamiltonian 0 w *ᵥ Pi.single (5 : Fin 6) 1 = 0 := by
  ext i <;> fin_cases i <;>
    simp [sshSixHamiltonian, Matrix.mulVec, Matrix.dotProduct, sum_univ_six,
      Matrix.of_apply]

/-- Second-quantized six-site SSH Hamiltonian. -/
def sshSixFockHamiltonian (v w : ℂ) :
    Matrix (Finset (Fin 6)) (Finset (Fin 6)) ℂ :=
  secondQuantized (sshSixHamiltonian v w)

/-- `thm-ssh-six-fock-one-particle`: the one-particle sector of the
second-quantized six-site Hamiltonian is the single-particle matrix. -/
theorem sshSix_fock_one_particle (v w : ℂ) (ψ : Fin 6 → ℂ) :
    sshSixFockHamiltonian v w *ᵥ oneParticleState ψ =
      oneParticleState (sshSixHamiltonian v w *ᵥ ψ) :=
  secondQuantized_oneParticle (sshSixHamiltonian v w) ψ

/-- `thm-ssh-six-fock-zero-modes`: at `v = 0`, the left and right edge
one-particle states are exact Fock-space zero modes. -/
theorem sshSix_fock_zero_modes (w : ℂ) :
    sshSixFockHamiltonian 0 w *ᵥ fockBasis ({0} : Finset (Fin 6)) = 0 ∧
      sshSixFockHamiltonian 0 w *ᵥ fockBasis ({5} : Finset (Fin 6)) = 0 := by
  constructor
  · rw [← oneParticleState_single (0 : Fin 6)]
    rw [sshSixFockHamiltonian, secondQuantized_oneParticle]
    rw [sshSix_zero_mode_left]
    simp [oneParticleState]
  · rw [← oneParticleState_single (5 : Fin 6)]
    rw [sshSixFockHamiltonian, secondQuantized_oneParticle]
    rw [sshSix_zero_mode_right]
    simp [oneParticleState]

/-- `thm-ssh-six-fock-number-conservation`: the total number operator
commutes with the six-site Fock Hamiltonian. -/
theorem sshSix_fock_number_conservation (v w : ℂ) :
    totalNumber * sshSixFockHamiltonian v w =
      sshSixFockHamiltonian v w * totalNumber := by
  rw [sshSixFockHamiltonian]
  exact secondQuantized_number_conservation (sshSixHamiltonian v w)

/-- `thm-ssh-six-fock-hermitian`: the six-site Fock Hamiltonian is Hermitian
for real hoppings. -/
theorem sshSix_fock_hermitian (v w : ℝ) :
    (sshSixFockHamiltonian (v : ℂ) (w : ℂ)).IsHermitian := by
  rw [sshSixFockHamiltonian]
  exact secondQuantized_isHermitian (sshSixHamiltonian (v : ℂ) (w : ℂ))
    (sshSix_hamiltonian_hermitian v w)

/-- `thm-ssh-six-fock-sector-dimensions`: the `k`-particle sector of the
six-mode Fock space has dimension `Nat.choose 6 k`. -/
theorem sshSix_fock_sector_dimensions (k : ℕ) :
    Fintype.card {S : Finset (Fin 6) // S.card = k} = Nat.choose 6 k := by
  rw [Fintype.card_finset_len, Fintype.card_fin]

end LoomSciPhys
