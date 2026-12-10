import Mathlib.Data.Complex.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Spin-1/2 algebra

This file formalizes the finite-dimensional spin-1/2 definitions and the
elementary identities stated in `content/en/condensed-matter/spin.md`,
including the two-spin singlet/triplet spectrum. The definitions and
theorems below are kernel-checked.

Conventions:

* `ℂ` is the complex field;
* `hbar = 1`;
* the computational basis is `up = (1, 0)` and `down = (0, 1)`;
* matrices act by `Matrix.mulVec`.
-/

open Matrix

namespace LoomSciPhys

noncomputable section

set_option maxHeartbeats 800000
set_option linter.unnecessarySeqFocus false
set_option linter.unusedTactic false
set_option linter.unreachableTactic false

abbrev SpinHalf := Fin 2 → ℂ

/-- Computational basis vector `|up>`. -/
def up : SpinHalf := ![1, 0]

/-- Computational basis vector `|down>`. -/
def down : SpinHalf := ![0, 1]

/-- Pauli matrix `sigma_x`. -/
def pauliX : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]

/-- Pauli matrix `sigma_y`. -/
def pauliY : Matrix (Fin 2) (Fin 2) ℂ := !![0, -Complex.I; Complex.I, 0]

/-- Pauli matrix `sigma_z`. -/
def pauliZ : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]

/-- Indexed Pauli matrices: `0 = x`, `1 = y`, `2 = z`. -/
def pauli (i : Fin 3) : Matrix (Fin 2) (Fin 2) ℂ :=
  ![pauliX, pauliY, pauliZ] i

/-- Spin operator `S_x = (1/2) sigma_x`. -/
def spinX : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • pauliX

/-- Spin operator `S_y = (1/2) sigma_y`. -/
def spinY : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • pauliY

/-- Spin operator `S_z = (1/2) sigma_z`. -/
def spinZ : Matrix (Fin 2) (Fin 2) ℂ := (1 / 2 : ℂ) • pauliZ

/-- Indexed spin operators: `0 = x`, `1 = y`, `2 = z`. -/
def spin (i : Fin 3) : Matrix (Fin 2) (Fin 2) ℂ :=
  if i = 0 then spinX else if i = 1 then spinY else spinZ

/-- Raising operator `S_+ = S_x + i S_y`. -/
def spinPlus : Matrix (Fin 2) (Fin 2) ℂ := spinX + Complex.I • spinY

/-- Lowering operator `S_- = S_x - i S_y`. -/
def spinMinus : Matrix (Fin 2) (Fin 2) ℂ := spinX - Complex.I • spinY

/-- Total spin squared `S^2 = S_x^2 + S_y^2 + S_z^2`. -/
def totalSpinSq : Matrix (Fin 2) (Fin 2) ℂ :=
  spinX * spinX + spinY * spinY + spinZ * spinZ

/-- Levi-Civita symbol with `epsilon_xyz = +1`. -/
def epsilon (i j k : Fin 3) : ℂ :=
  if (i = 0 ∧ j = 1 ∧ k = 2) ∨ (i = 1 ∧ j = 2 ∧ k = 0) ∨
      (i = 2 ∧ j = 0 ∧ k = 1) then 1
  else if (i = 0 ∧ j = 2 ∧ k = 1) ∨ (i = 2 ∧ j = 1 ∧ k = 0) ∨
      (i = 1 ∧ j = 0 ∧ k = 2) then -1
  else 0

/-- `thm-pauli-algebra`: the Pauli matrices satisfy the standard product
relation. -/
theorem pauli_algebra (i j : Fin 3) :
    pauli i * pauli j =
      (if i = j then (1 : ℂ) else 0) • (1 : Matrix (Fin 2) (Fin 2) ℂ) +
        Complex.I • (∑ k : Fin 3, epsilon i j k • pauli k) := by
  fin_cases i <;> fin_cases j <;>
    ext a b <;> fin_cases a <;> fin_cases b <;>
    simp [pauli, pauliX, pauliY, pauliZ, epsilon, Matrix.mul_apply,
      Fin.sum_univ_three]

/-- `thm-spin-commutation`: spin operators satisfy the angular-momentum
commutation relation. -/
theorem spin_commutation (i j : Fin 3) :
    spin i * spin j - spin j * spin i =
      Complex.I • (∑ k : Fin 3, epsilon i j k • spin k) := by
  fin_cases i <;> fin_cases j <;>
    ext a b <;> fin_cases a <;> fin_cases b <;>
    simp [spin, spinX, spinY, spinZ, pauliX, pauliY, pauliZ, epsilon,
      Matrix.mul_apply, Fin.sum_univ_three] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-casimir-spin-half`: the Casimir eigenvalue for spin-1/2. -/
theorem casimir_spin_half :
    totalSpinSq = (3 / 4 : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
  ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [totalSpinSq, spinX, spinY, spinZ, pauliX, pauliY, pauliZ] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-sz-spectrum`, positive eigenvalue. -/
theorem sz_up : spinZ *ᵥ up = (1 / 2 : ℂ) • up := by
  ext i <;> fin_cases i <;> simp [spinZ, pauliZ, up] <;> norm_num

/-- `thm-sz-spectrum`, negative eigenvalue. -/
theorem sz_down : spinZ *ᵥ down = (-1 / 2 : ℂ) • down := by
  ext i <;> fin_cases i <;> simp [spinZ, pauliZ, down] <;> norm_num

/-- `thm-ladder-spin-half`, raising on `|down>`. -/
theorem ladder_plus_down : spinPlus *ᵥ down = up := by
  ext i <;> fin_cases i <;>
    simp [spinPlus, spinX, spinY, pauliX, pauliY, up, down] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-ladder-spin-half`, raising on `|up>`. -/
theorem ladder_plus_up : spinPlus *ᵥ up = 0 := by
  ext i <;> fin_cases i <;>
    simp [spinPlus, spinX, spinY, pauliX, pauliY, up, down] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-ladder-spin-half`, lowering on `|up>`. -/
theorem ladder_minus_up : spinMinus *ᵥ up = down := by
  ext i <;> fin_cases i <;>
    simp [spinMinus, spinX, spinY, pauliX, pauliY, up, down] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-ladder-spin-half`, lowering on `|down>`. -/
theorem ladder_minus_down : spinMinus *ᵥ down = 0 := by
  ext i <;> fin_cases i <;>
    simp [spinMinus, spinX, spinY, pauliX, pauliY, up, down] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-! ## Two spin-1/2 objects -/

/-- Four-dimensional state space in the ordered product basis
`|up up>, |up down>, |down up>, |down down>`. -/
abbrev TwoSpin := Fin 4 → ℂ

/-- Total `S_x` for two spin-1/2 objects. -/
def twoSpinSx : Matrix (Fin 4) (Fin 4) ℂ :=
  (1 / 2 : ℂ) • !![0, 1, 1, 0; 1, 0, 0, 1; 1, 0, 0, 1; 0, 1, 1, 0]

/-- Total `S_y` for two spin-1/2 objects. -/
def twoSpinSy : Matrix (Fin 4) (Fin 4) ℂ :=
  (1 / 2 : ℂ) •
    !![0, -Complex.I, -Complex.I, 0;
       Complex.I, 0, 0, -Complex.I;
       Complex.I, 0, 0, -Complex.I;
       0, Complex.I, Complex.I, 0]

/-- Total `S_z` for two spin-1/2 objects. -/
def twoSpinSz : Matrix (Fin 4) (Fin 4) ℂ :=
  !![1, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, -1]

/-- Total `S^2` for two spin-1/2 objects. -/
def twoSpinSq : Matrix (Fin 4) (Fin 4) ℂ :=
  twoSpinSx * twoSpinSx + twoSpinSy * twoSpinSy + twoSpinSz * twoSpinSz

/-- The scalar `sqrt(2)` embedded in `ℂ`. -/
def sqrt2c : ℂ := (Real.sqrt 2 : ℂ)

/-- Normalized singlet `( |up down> - |down up> ) / sqrt(2)`. -/
def singlet : TwoSpin := ![0, 1 / sqrt2c, -1 / sqrt2c, 0]

/-- Normalized triplet `m = 0`. -/
def triplet0 : TwoSpin := ![0, 1 / sqrt2c, 1 / sqrt2c, 0]

/-- Triplet `m = +1`. -/
def tripletPlus : TwoSpin := ![1, 0, 0, 0]

/-- Triplet `m = -1`. -/
def tripletMinus : TwoSpin := ![0, 0, 0, 1]

/-- `thm-two-spin-singlet-triplet`: the singlet has total spin zero. -/
theorem two_spin_singlet_sq : twoSpinSq *ᵥ singlet = 0 := by
  ext i <;> fin_cases i <;>
    simp [twoSpinSq, twoSpinSx, twoSpinSy, twoSpinSz, singlet, sqrt2c,
      Matrix.mul_apply, Fin.sum_univ_four] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-two-spin-singlet-triplet`: the `m = 0` triplet has total spin two. -/
theorem two_spin_triplet0_sq : twoSpinSq *ᵥ triplet0 = (2 : ℂ) • triplet0 := by
  ext i <;> fin_cases i <;>
    simp [twoSpinSq, twoSpinSx, twoSpinSy, twoSpinSz, triplet0, sqrt2c,
      Matrix.mul_apply, Fin.sum_univ_four] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num <;> ring

/-- `thm-two-spin-singlet-triplet`: the `m = +1` triplet has total spin two. -/
theorem two_spin_triplet_plus_sq :
    twoSpinSq *ᵥ tripletPlus = (2 : ℂ) • tripletPlus := by
  ext i <;> fin_cases i <;>
    simp [twoSpinSq, twoSpinSx, twoSpinSy, twoSpinSz, tripletPlus,
      Matrix.mul_apply, Fin.sum_univ_four] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-two-spin-singlet-triplet`: the `m = -1` triplet has total spin two. -/
theorem two_spin_triplet_minus_sq :
    twoSpinSq *ᵥ tripletMinus = (2 : ℂ) • tripletMinus := by
  ext i <;> fin_cases i <;>
    simp [twoSpinSq, twoSpinSx, twoSpinSy, twoSpinSz, tripletMinus,
      Matrix.mul_apply, Fin.sum_univ_four] <;>
    ring_nf <;> rw [Complex.I_sq] <;> norm_num

/-- `thm-two-spin-singlet-triplet`: the singlet has `S_z = 0`. -/
theorem two_spin_singlet_sz : twoSpinSz *ᵥ singlet = 0 := by
  ext i <;> fin_cases i <;> simp [twoSpinSz, singlet, sqrt2c]

/-- `thm-two-spin-singlet-triplet`: the `m = 0` triplet has `S_z = 0`. -/
theorem two_spin_triplet0_sz : twoSpinSz *ᵥ triplet0 = 0 := by
  ext i <;> fin_cases i <;> simp [twoSpinSz, triplet0, sqrt2c]

/-- `thm-two-spin-singlet-triplet`: the `m = +1` triplet has `S_z = +1`. -/
theorem two_spin_triplet_plus_sz :
    twoSpinSz *ᵥ tripletPlus = (1 : ℂ) • tripletPlus := by
  ext i <;> fin_cases i <;> simp [twoSpinSz, tripletPlus]

/-- `thm-two-spin-singlet-triplet`: the `m = -1` triplet has `S_z = -1`. -/
theorem two_spin_triplet_minus_sz :
    twoSpinSz *ᵥ tripletMinus = (-1 : ℂ) • tripletMinus := by
  ext i <;> fin_cases i <;> simp [twoSpinSz, tripletMinus]

end

end LoomSciPhys
