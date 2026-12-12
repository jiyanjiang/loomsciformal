import LoomSciPhys.SecondQuantization
import Mathlib.LinearAlgebra.Matrix.Hermitian

/-!
# Basic many-body structure of finite second quantization

For the finite second-quantized operator

`∑ i j, h i j • (c_i† c_j)`,

this file proves two structural facts:

- the total number operator commutes with the second-quantized operator;
- if `h` is Hermitian, then the second-quantized operator is Hermitian.

Both statements are finite-dimensional and independent of the thermodynamic
limit.  They are used for the four-site SSH chain in
`LoomSciPhys/SSHManyBody.lean`.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Total occupation number operator, diagonal in the occupation basis. -/
def totalNumber {N : ℕ} : Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ :=
  Matrix.diagonal fun S => (S.card : ℂ)

/-- The total number operator acts on an occupation basis state by its cardinality. -/
lemma totalNumber_basis {N : ℕ} (S : Finset (Fin N)) :
    totalNumber *ᵥ fockBasis S = (S.card : ℂ) • fockBasis S := by
  rw [totalNumber, fockBasis, Matrix.diagonal_mulVec_single]
  rw [← Pi.single_smul']
  simp

/-- Inserting a mode above a removed mode preserves the occupation cardinality. -/
lemma card_insert_erase {N : ℕ} {S : Finset (Fin N)} {i j : Fin N}
    (hj : j ∈ S) (hi : i ∉ S) :
    (insert i (S.erase j)).card = S.card := by
  rw [Finset.card_insert_of_not_mem]
  · exact Finset.card_erase_add_one hj
  · rw [Finset.mem_erase]
    exact fun h => hi h.2

/-- Every bilinear `c_i† c_j` commutes with the total number operator. -/
lemma totalNumber_commute_bilinear {N : ℕ} (i j : Fin N) :
    totalNumber * (fockCreate i * fockAnnihilate j) =
      (fockCreate i * fockAnnihilate j) * totalNumber := by
  apply ext_of_basis
  intro S
  conv_lhs => rw [← Matrix.mulVec_mulVec]
  conv_rhs => rw [← Matrix.mulVec_mulVec]
  by_cases hij : i = j
  · subst j
    by_cases hi : i ∈ S
    · conv_lhs =>
        rw [fockCreate_annihilate_basis_self, if_pos hi]
        rw [Matrix.mulVec_smul, totalNumber_basis, smul_smul]
      conv_rhs =>
        rw [totalNumber_basis, Matrix.mulVec_smul]
        rw [fockCreate_annihilate_basis_self, if_pos hi, smul_smul]
      rw [mul_comm]
    · conv_lhs =>
        rw [fockCreate_annihilate_basis_self, if_neg hi]
        rw [Matrix.mulVec_zero]
      conv_rhs =>
        rw [totalNumber_basis, Matrix.mulVec_smul]
        rw [fockCreate_annihilate_basis_self, if_neg hi]
      simp
  · by_cases hj : j ∈ S
    · by_cases hi : i ∈ S
      · conv_lhs =>
          rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij)]
          rw [if_pos hj, if_pos hi]
        conv_rhs =>
          rw [totalNumber_basis, Matrix.mulVec_smul]
          rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij)]
          rw [if_pos hj, if_pos hi]
        simp
      · conv_lhs =>
          rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij)]
          rw [if_pos hj, if_neg hi]
          rw [Matrix.mulVec_smul, totalNumber_basis]
          rw [card_insert_erase hj hi]
          rw [smul_smul]
        conv_rhs =>
          rw [totalNumber_basis, Matrix.mulVec_smul]
          rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij)]
          rw [if_pos hj, if_neg hi]
          rw [smul_smul]
        rw [mul_comm]
    · conv_lhs =>
        rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij)]
        rw [if_neg hj]
        rw [Matrix.mulVec_zero]
      conv_rhs =>
        rw [totalNumber_basis, Matrix.mulVec_smul]
        rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij)]
        rw [if_neg hj]
      simp

/-- `thm-second-quantized-number-conservation`: the total number operator
commutes with every finite second-quantized operator. -/
theorem secondQuantized_number_conservation {N : ℕ}
    (h : Matrix (Fin N) (Fin N) ℂ) :
    totalNumber * secondQuantized h = secondQuantized h * totalNumber := by
  rw [secondQuantized]
  simp only [Finset.mul_sum, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  simp only [Matrix.mul_smul, Matrix.smul_mul]
  rw [totalNumber_commute_bilinear i j]

/-- The conjugate transpose of a creation operator is the corresponding
annihilation operator. -/
lemma fockCreate_conjTranspose {N : ℕ} (i : Fin N) :
    (fockCreate i)ᴴ = fockAnnihilate i := by
  ext S T
  rw [Matrix.conjTranspose_apply]
  rw [fockCreate, fockAnnihilate]
  simp only [Matrix.of_apply]
  by_cases hL : i ∉ S ∧ T = insert i S
  · have hT : i ∈ T := by rw [hL.2]; simp
    have hS : S = T.erase i := by
      rw [hL.2, Finset.erase_insert hL.1]
    have hR : i ∈ T ∧ S = T.erase i := ⟨hT, hS⟩
    rw [if_pos hL, if_pos hR]
    rw [show star (fockSign S i) = fockSign S i by
      unfold fockSign
      simp]
    rw [hS, fockSign_erase_self hT]
  · have hRfalse : ¬(i ∈ T ∧ S = T.erase i) := by
      rintro ⟨hT, hS⟩
      apply hL
      constructor
      · rw [hS]
        exact Finset.not_mem_erase i T
      · rw [hS, Finset.insert_erase hT]
    rw [if_neg hL, if_neg hRfalse]
    simp

/-- The conjugate transpose of an annihilation operator is the corresponding
creation operator. -/
lemma fockAnnihilate_conjTranspose {N : ℕ} (i : Fin N) :
    (fockAnnihilate i)ᴴ = fockCreate i := by
  rw [← fockCreate_conjTranspose i, Matrix.conjTranspose_conjTranspose]

/-- The conjugate transpose of `c_i† c_j` is `c_j† c_i`. -/
lemma fockBilinear_conjTranspose {N : ℕ} (i j : Fin N) :
    (fockCreate i * fockAnnihilate j)ᴴ = fockCreate j * fockAnnihilate i := by
  rw [Matrix.conjTranspose_mul, fockAnnihilate_conjTranspose, fockCreate_conjTranspose]

/-- `thm-second-quantized-hermitian`: second quantization preserves
Hermiticity of the single-particle matrix. -/
theorem secondQuantized_isHermitian {N : ℕ}
    (h : Matrix (Fin N) (Fin N) ℂ) (hh : h.IsHermitian) :
    (secondQuantized h).IsHermitian := by
  rw [Matrix.IsHermitian]
  rw [show (secondQuantized h)ᴴ =
      ∑ i, ∑ j, star (h i j) • (fockCreate j * fockAnnihilate i) by
    rw [secondQuantized]
    simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_smul,
      fockBilinear_conjTranspose]]
  have hstar : ∀ i j : Fin N, star (h i j) = h j i := by
    intro i j
    exact hh.apply j i
  simp_rw [hstar]
  rw [Finset.sum_comm]
  rfl

end LoomSciPhys
