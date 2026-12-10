import LoomSciPhys.Spin
import Mathlib.Tactic.Module

/-!
# Heisenberg dimer

The two-spin Heisenberg dimer

`H = J S_1 · S_2`

with `hbar = 1`, acting on the four-dimensional two-spin sector from
`LoomSciPhys.Spin`.

The singlet has energy `-3J/4`; every triplet state has energy `J/4`.
The composition edge from `cm-spin` to this chapter is the two-spin sector
and the singlet/triplet basis.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

/-- The exchange dot product `S_1 · S_2`, expressed through the total spin
squared: `S^2 = S_1^2 + S_2^2 + 2 S_1 · S_2`, with
`S_1^2 = S_2^2 = 3/4`. -/
def twoSpinDot : Matrix (Fin 4) (Fin 4) ℂ :=
  (1 / 2 : ℂ) •
    (twoSpinSq - (3 / 2 : ℂ) • (1 : Matrix (Fin 4) (Fin 4) ℂ))

/-- Heisenberg dimer Hamiltonian `H = J S_1 · S_2`. -/
def dimerHamiltonian (J : ℂ) : Matrix (Fin 4) (Fin 4) ℂ :=
  J • twoSpinDot

/-- `S_1 · S_2` on the singlet. -/
theorem twoSpinDot_singlet :
    twoSpinDot *ᵥ singlet = (-3 / 4 : ℂ) • singlet := by
  rw [twoSpinDot, Matrix.smul_mulVec_assoc, Matrix.sub_mulVec,
      Matrix.smul_mulVec_assoc, Matrix.one_mulVec, two_spin_singlet_sq]
  simp [smul_smul]
  module

/-- `S_1 · S_2` on the `m = 0` triplet. -/
theorem twoSpinDot_triplet0 :
    twoSpinDot *ᵥ triplet0 = (1 / 4 : ℂ) • triplet0 := by
  rw [twoSpinDot, Matrix.smul_mulVec_assoc, Matrix.sub_mulVec,
      Matrix.smul_mulVec_assoc, Matrix.one_mulVec, two_spin_triplet0_sq]
  simp [smul_smul]
  module

/-- `S_1 · S_2` on the `m = +1` triplet. -/
theorem twoSpinDot_triplet_plus :
    twoSpinDot *ᵥ tripletPlus = (1 / 4 : ℂ) • tripletPlus := by
  rw [twoSpinDot, Matrix.smul_mulVec_assoc, Matrix.sub_mulVec,
      Matrix.smul_mulVec_assoc, Matrix.one_mulVec, two_spin_triplet_plus_sq]
  simp [smul_smul]
  module

/-- `S_1 · S_2` on the `m = -1` triplet. -/
theorem twoSpinDot_triplet_minus :
    twoSpinDot *ᵥ tripletMinus = (1 / 4 : ℂ) • tripletMinus := by
  rw [twoSpinDot, Matrix.smul_mulVec_assoc, Matrix.sub_mulVec,
      Matrix.smul_mulVec_assoc, Matrix.one_mulVec, two_spin_triplet_minus_sq]
  simp [smul_smul]
  module

/-- `thm-dimer-singlet-energy`: the singlet energy is `-3J/4`. -/
theorem dimer_singlet_energy (J : ℂ) :
    dimerHamiltonian J *ᵥ singlet = (-(3 / 4) * J) • singlet := by
  rw [dimerHamiltonian, Matrix.smul_mulVec_assoc, twoSpinDot_singlet,
      smul_smul]
  congr 1
  ring

/-- `thm-dimer-triplet-energy`, `m = 0`. -/
theorem dimer_triplet0_energy (J : ℂ) :
    dimerHamiltonian J *ᵥ triplet0 = ((1 / 4) * J) • triplet0 := by
  rw [dimerHamiltonian, Matrix.smul_mulVec_assoc, twoSpinDot_triplet0,
      smul_smul]
  congr 1
  ring

/-- `thm-dimer-triplet-energy`, `m = +1`. -/
theorem dimer_triplet_plus_energy (J : ℂ) :
    dimerHamiltonian J *ᵥ tripletPlus = ((1 / 4) * J) • tripletPlus := by
  rw [dimerHamiltonian, Matrix.smul_mulVec_assoc, twoSpinDot_triplet_plus,
      smul_smul]
  congr 1
  ring

/-- `thm-dimer-triplet-energy`, `m = -1`. -/
theorem dimer_triplet_minus_energy (J : ℂ) :
    dimerHamiltonian J *ᵥ tripletMinus = ((1 / 4) * J) • tripletMinus := by
  rw [dimerHamiltonian, Matrix.smul_mulVec_assoc, twoSpinDot_triplet_minus,
      smul_smul]
  congr 1
  ring

/-- The singlet-triplet gap is `J`. -/
theorem dimer_energy_gap (J : ℂ) :
    ((1 / 4) * J) - (-(3 / 4) * J) = J := by
  ring

end LoomSciPhys
