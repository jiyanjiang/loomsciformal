import LoomSciPhys.SecondQuantizationProperties

/-!
# Finite chiral conjugation on Fock space

For a sign function `γ : Fin N → ℂ` with `γ i * γ i = 1`, define the diagonal
Fock-space operator

`U_γ |S> = (∏ i in S, γ i) |S>`.

This operator implements the single-particle sign change
`c_i ↦ γ_i c_i`.  Consequently it conjugates a fermionic bilinear by
`c_i† c_j ↦ γ_i γ_j c_i† c_j`, and hence conjugates second quantization by

`U_γ H_F(h) U_γ = H_F(γ_i γ_j h_ij)`.

This is the finite-dimensional algebraic core of chiral symmetry.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Product of the sign function over an occupation set. -/
def chiralSign {N : ℕ} (γ : Fin N → ℂ) (S : Finset (Fin N)) : ℂ :=
  ∏ i in S, γ i

/-- Diagonal Fock-space operator implementing the sign change `c_i ↦ γ_i c_i`. -/
def fockChiral {N : ℕ} (γ : Fin N → ℂ) :
    Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ :=
  Matrix.diagonal fun S => chiralSign γ S

/-- Action of the chiral operator on an occupation basis state. -/
lemma fockChiral_basis {N : ℕ} (γ : Fin N → ℂ) (S : Finset (Fin N)) :
    fockChiral γ *ᵥ fockBasis S = chiralSign γ S • fockBasis S := by
  rw [fockChiral, fockBasis, Matrix.diagonal_mulVec_single]
  rw [← Pi.single_smul']
  simp [chiralSign]

/-- Inserting a mode multiplies the chiral sign by that mode's sign. -/
lemma chiralSign_insert {N : ℕ} (γ : Fin N → ℂ) {i : Fin N} {S : Finset (Fin N)}
    (h : i ∉ S) :
    chiralSign γ (insert i S) = γ i * chiralSign γ S := by
  unfold chiralSign
  rw [Finset.prod_insert h]

/-- Removing a mode multiplies the chiral sign by that mode's sign, provided
the sign squares to one. -/
lemma chiralSign_erase {N : ℕ} (γ : Fin N → ℂ) {i : Fin N} {S : Finset (Fin N)}
    (hγ : ∀ i, γ i * γ i = 1) (h : i ∈ S) :
    chiralSign γ (S.erase i) = γ i * chiralSign γ S := by
  have hprod : chiralSign γ S = γ i * chiralSign γ (S.erase i) := by
    conv_lhs => rw [← Finset.insert_erase h]
    exact chiralSign_insert γ (Finset.not_mem_erase i S)
  unfold chiralSign at hprod ⊢
  calc
    ∏ i in S.erase i, γ i = 1 * ∏ i in S.erase i, γ i := by simp
    _ = (γ i * γ i) * ∏ i in S.erase i, γ i := by rw [hγ i]
    _ = γ i * (γ i * ∏ i in S.erase i, γ i) := by ring
    _ = γ i * ∏ i in S, γ i := by rw [hprod]

/-- The chiral sign of an occupation set squares to one. -/
lemma chiralSign_sq {N : ℕ} (γ : Fin N → ℂ) (hγ : ∀ i, γ i * γ i = 1)
    (S : Finset (Fin N)) :
    chiralSign γ S * chiralSign γ S = 1 := by
  unfold chiralSign
  rw [← Finset.prod_mul_distrib]
  simp [hγ]

/-- The chiral operator is an involution. -/
lemma fockChiral_square {N : ℕ} (γ : Fin N → ℂ) (hγ : ∀ i, γ i * γ i = 1) :
    fockChiral γ * fockChiral γ = 1 := by
  apply ext_of_basis
  intro S
  conv_lhs => rw [← Matrix.mulVec_mulVec]
  rw [fockChiral_basis, Matrix.mulVec_smul, fockChiral_basis]
  rw [smul_smul, chiralSign_sq γ hγ S]
  simp

/-- Chiral conjugation sends `c_i† c_j` to `γ_i γ_j c_i† c_j`. -/
lemma fockChiral_bilinear {N : ℕ} (γ : Fin N → ℂ) (hγ : ∀ i, γ i * γ i = 1)
    (i j : Fin N) :
    fockChiral γ * (fockCreate i * fockAnnihilate j) * fockChiral γ =
      (γ i * γ j) • (fockCreate i * fockAnnihilate j) := by
  apply ext_of_basis
  intro S
  conv_lhs =>
    rw [show
      (fockChiral γ * (fockCreate i * fockAnnihilate j) * fockChiral γ) *ᵥ fockBasis S =
        fockChiral γ *ᵥ ((fockCreate i * fockAnnihilate j) *ᵥ
          (fockChiral γ *ᵥ fockBasis S)) by
        rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]]
  conv_rhs => rw [smul_mulVec']
  rw [fockChiral_basis, Matrix.mulVec_smul, Matrix.mulVec_smul]
  by_cases hij : i = j
  · subst j
    by_cases hi : i ∈ S
    · rw [fockCreate_annihilate_basis_self, if_pos hi]
      rw [Matrix.mulVec_smul, fockChiral_basis]
      simp only [smul_smul]
      congr 1
      rw [show chiralSign γ S *
          (fockSign S i * fockSign (S.erase i) i * chiralSign γ S) =
          fockSign S i * fockSign (S.erase i) i by
        calc
          chiralSign γ S * (fockSign S i * fockSign (S.erase i) i * chiralSign γ S)
              = (fockSign S i * fockSign (S.erase i) i) *
                  (chiralSign γ S * chiralSign γ S) := by ring
          _ = (fockSign S i * fockSign (S.erase i) i) * 1 := by
                rw [chiralSign_sq γ hγ S]
          _ = fockSign S i * fockSign (S.erase i) i := by ring]
      rw [hγ i]
      ring
    · rw [fockCreate_annihilate_basis_self, if_neg hi]
      simp
  · by_cases hj : j ∈ S
    · by_cases hi : i ∈ S
      · rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij), if_pos hj, if_pos hi]
        simp
      · rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij), if_pos hj, if_neg hi]
        rw [Matrix.mulVec_smul, fockChiral_basis]
        rw [chiralSign_insert γ (by
          rw [Finset.mem_erase]
          exact fun h => hi h.2)]
        rw [chiralSign_erase γ hγ hj]
        simp only [smul_smul]
        congr 1
        rw [show chiralSign γ S *
            (fockSign S j * fockSign (S.erase j) i *
              (γ i * (γ j * chiralSign γ S))) =
            (γ i * γ j) * (fockSign S j * fockSign (S.erase j) i) by
          calc
            chiralSign γ S *
                (fockSign S j * fockSign (S.erase j) i *
                  (γ i * (γ j * chiralSign γ S)))
                = (γ i * γ j) * (fockSign S j * fockSign (S.erase j) i) *
                    (chiralSign γ S * chiralSign γ S) := by ring
            _ = (γ i * γ j) * (fockSign S j * fockSign (S.erase j) i) * 1 := by
                  rw [chiralSign_sq γ hγ S]
            _ = (γ i * γ j) * (fockSign S j * fockSign (S.erase j) i) := by ring]
    · rw [fockCreate_annihilate_basis_of_ne (Ne.symm hij), if_neg hj]
      simp

/-- Chiral conjugation of a second-quantized operator multiplies the
single-particle coefficients by `γ_i γ_j`. -/
lemma fockChiral_secondQuantized {N : ℕ} (γ : Fin N → ℂ)
    (hγ : ∀ i, γ i * γ i = 1) (h : Matrix (Fin N) (Fin N) ℂ) :
    fockChiral γ * secondQuantized h * fockChiral γ =
      secondQuantized (fun i j => γ i * γ j * h i j) := by
  rw [secondQuantized]
  simp only [Finset.mul_sum, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rw [Matrix.mul_smul, Matrix.smul_mul]
  rw [fockChiral_bilinear γ hγ i j]
  simp [smul_smul, mul_assoc, mul_comm, mul_left_comm]

end LoomSciPhys
