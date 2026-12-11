import LoomSciPhys.HeisenbergDimer
import Mathlib.LinearAlgebra.Matrix.Hermitian
import Mathlib.Tactic

/-!
# Three-spin Heisenberg triangle

The symmetric three-spin Heisenberg triangle

`H = J (S_A · S_B + S_B · S_C + S_A · S_C)`

on the eight-dimensional product basis

`|up up up>, |up up down>, |up down up>, |up down down>,
 |down up up>, |down up down>, |down down up>, |down down down>`.

For the symmetric triangle the Hamiltonian is diagonal in the total-spin
basis: the quartet has energy `3J/4` and the two doublets have energy
`-3J/4`.

The explicit eigenvectors below are intentionally unnormalized.  Their
normalization does not affect the eigenvalue equations, and keeping the
rational coefficients makes the kernel proof small.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 800000
set_option linter.unnecessarySeqFocus false
set_option linter.unusedTactic false
set_option linter.unreachableTactic false

/-- Eight-dimensional three-spin product space. -/
abbrev ThreeSpin := Fin 8 → ℂ

/-- The symmetric triangle Hamiltonian in units of `J`, written in the
ordered product basis documented at the top of the file. -/
def threeSpinHamiltonianUnit : Matrix (Fin 8) (Fin 8) ℂ :=
  Matrix.of fun i j =>
    if i = j then
      if i = 0 ∨ i = 7 then (3 / 4 : ℂ) else (-1 / 4 : ℂ)
    else if (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨
            (i = 1 ∧ j = 4) ∨ (i = 4 ∧ j = 1) ∨
            (i = 2 ∧ j = 4) ∨ (i = 4 ∧ j = 2) ∨
            (i = 3 ∧ j = 5) ∨ (i = 5 ∧ j = 3) ∨
            (i = 3 ∧ j = 6) ∨ (i = 6 ∧ j = 3) ∨
            (i = 5 ∧ j = 6) ∨ (i = 6 ∧ j = 5) then
      (1 / 2 : ℂ)
    else 0

/-- Symmetric three-spin Heisenberg Hamiltonian `H = J * H_unit`. -/
def threeSpinHamiltonian (J : ℂ) : Matrix (Fin 8) (Fin 8) ℂ :=
  J • threeSpinHamiltonianUnit

/-- Basis vector `e_i`. -/
def threeSpinBasis (i : Fin 8) : ThreeSpin := Pi.single i 1

/-- Quartet `|3/2, 3/2>`. -/
def quartet32 : ThreeSpin := threeSpinBasis 0

/-- Quartet `|3/2, 1/2>` (unnormalized). -/
def quartet12 : ThreeSpin :=
  threeSpinBasis 1 + threeSpinBasis 2 + threeSpinBasis 4

/-- Quartet `|3/2, -1/2>` (unnormalized). -/
def quartetMinus12 : ThreeSpin :=
  threeSpinBasis 3 + threeSpinBasis 5 + threeSpinBasis 6

/-- Quartet `|3/2, -3/2>`. -/
def quartetMinus32 : ThreeSpin := threeSpinBasis 7

/-- Doublet `|1/2, 1/2>_A` (unnormalized). -/
def doubletPlusA : ThreeSpin := threeSpinBasis 1 - threeSpinBasis 2

/-- Doublet `|1/2, 1/2>_B` (unnormalized). -/
def doubletPlusB : ThreeSpin :=
  threeSpinBasis 1 + threeSpinBasis 2 - threeSpinBasis 4 - threeSpinBasis 4

/-- Doublet `|1/2, -1/2>_A` (unnormalized). -/
def doubletMinusA : ThreeSpin := threeSpinBasis 3 - threeSpinBasis 5

/-- Doublet `|1/2, -1/2>_B` (unnormalized). -/
def doubletMinusB : ThreeSpin :=
  threeSpinBasis 3 + threeSpinBasis 5 - threeSpinBasis 6 - threeSpinBasis 6

/-- `thm-three-spin-hamiltonian-hermitian`: for real `J`, the symmetric
triangle Hamiltonian is Hermitian. -/
theorem threeSpin_hamiltonian_hermitian (J : ℝ) :
    (threeSpinHamiltonian (J : ℂ)).IsHermitian := by
  rw [Matrix.IsHermitian.ext_iff]
  intro i j
  fin_cases i <;> fin_cases j <;>
    simp [threeSpinHamiltonian, threeSpinHamiltonianUnit, Matrix.of_apply]

/-- Quartet `|3/2, 3/2>` energy. -/
theorem threeSpin_quartet32_energy :
    threeSpinHamiltonianUnit *ᵥ quartet32 = (3 / 4 : ℂ) • quartet32 := by
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, quartet32, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply]

/-- Quartet `|3/2, 1/2>` energy. -/
theorem threeSpin_quartet12_energy :
    threeSpinHamiltonianUnit *ᵥ quartet12 = (3 / 4 : ℂ) • quartet12 := by
  rw [quartet12, Matrix.mulVec_add, Matrix.mulVec_add]
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply] <;>
    ring_nf

/-- Quartet `|3/2, -1/2>` energy. -/
theorem threeSpin_quartetMinus12_energy :
    threeSpinHamiltonianUnit *ᵥ quartetMinus12 = (3 / 4 : ℂ) • quartetMinus12 := by
  rw [quartetMinus12, Matrix.mulVec_add, Matrix.mulVec_add]
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply] <;>
    ring_nf

/-- Quartet `|3/2, -3/2>` energy. -/
theorem threeSpin_quartetMinus32_energy :
    threeSpinHamiltonianUnit *ᵥ quartetMinus32 = (3 / 4 : ℂ) • quartetMinus32 := by
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, quartetMinus32, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply]

/-- Doublet `|1/2, 1/2>_A` energy. -/
theorem threeSpin_doubletPlusA_energy :
    threeSpinHamiltonianUnit *ᵥ doubletPlusA = (-3 / 4 : ℂ) • doubletPlusA := by
  rw [doubletPlusA, Matrix.mulVec_sub]
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply] <;>
    ring_nf

/-- Doublet `|1/2, 1/2>_B` energy. -/
theorem threeSpin_doubletPlusB_energy :
    threeSpinHamiltonianUnit *ᵥ doubletPlusB = (-3 / 4 : ℂ) • doubletPlusB := by
  rw [doubletPlusB, Matrix.mulVec_sub, Matrix.mulVec_sub, Matrix.mulVec_add]
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply] <;>
    ring_nf

/-- Doublet `|1/2, -1/2>_A` energy. -/
theorem threeSpin_doubletMinusA_energy :
    threeSpinHamiltonianUnit *ᵥ doubletMinusA = (-3 / 4 : ℂ) • doubletMinusA := by
  rw [doubletMinusA, Matrix.mulVec_sub]
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply] <;>
    ring_nf

/-- Doublet `|1/2, -1/2>_B` energy. -/
theorem threeSpin_doubletMinusB_energy :
    threeSpinHamiltonianUnit *ᵥ doubletMinusB = (-3 / 4 : ℂ) • doubletMinusB := by
  rw [doubletMinusB, Matrix.mulVec_sub, Matrix.mulVec_sub, Matrix.mulVec_add]
  ext i <;> fin_cases i <;>
    simp [threeSpinHamiltonianUnit, threeSpinBasis,
      Matrix.mul_apply, Fin.sum_univ_eight, Matrix.of_apply] <;>
    ring_nf

/-- `thm-three-spin-quartet-energy`: all four quartet states have energy
`3J/4`. -/
theorem threeSpin_quartet_energy (J : ℂ) :
    threeSpinHamiltonian J *ᵥ quartet32 = ((3 / 4) * J) • quartet32 ∧
    threeSpinHamiltonian J *ᵥ quartet12 = ((3 / 4) * J) • quartet12 ∧
    threeSpinHamiltonian J *ᵥ quartetMinus12 = ((3 / 4) * J) • quartetMinus12 ∧
    threeSpinHamiltonian J *ᵥ quartetMinus32 = ((3 / 4) * J) • quartetMinus32 := by
  constructor
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_quartet32_energy,
      smul_smul]
    ring_nf
  constructor
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_quartet12_energy,
      smul_smul]
    ring_nf
  constructor
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_quartetMinus12_energy,
      smul_smul]
    ring_nf
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_quartetMinus32_energy,
      smul_smul]
    ring_nf

/-- `thm-three-spin-doublet-energy`: all four doublet states have energy
`-3J/4`. -/
theorem threeSpin_doublet_energy (J : ℂ) :
    threeSpinHamiltonian J *ᵥ doubletPlusA = ((-3 / 4) * J) • doubletPlusA ∧
    threeSpinHamiltonian J *ᵥ doubletPlusB = ((-3 / 4) * J) • doubletPlusB ∧
    threeSpinHamiltonian J *ᵥ doubletMinusA = ((-3 / 4) * J) • doubletMinusA ∧
    threeSpinHamiltonian J *ᵥ doubletMinusB = ((-3 / 4) * J) • doubletMinusB := by
  constructor
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_doubletPlusA_energy,
      smul_smul]
    ring_nf
  constructor
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_doubletPlusB_energy,
      smul_smul]
    ring_nf
  constructor
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_doubletMinusA_energy,
      smul_smul]
    ring_nf
  · rw [threeSpinHamiltonian, Matrix.smul_mulVec_assoc, threeSpin_doubletMinusB_energy,
      smul_smul]
    ring_nf

/-- `thm-three-spin-gap`: the quartet-doublet gap is `3J/2`. -/
theorem threeSpin_energy_gap (J : ℂ) :
    ((3 / 4) * J) - ((-3 / 4) * J) = (3 / 2) * J := by
  ring

/-- `thm-three-spin-antiferromagnetic`: for positive `J`, the doublet lies
below the quartet. -/
theorem threeSpin_antiferromagnetic (J : ℝ) (hJ : 0 < J) :
    (-(3 / 4) * J) < ((3 / 4) * J) := by
  nlinarith

end LoomSciPhys
