import LoomSciPhys.FockN
import Mathlib.LinearAlgebra.Matrix.ToLin

/-!
# Finite second quantization on a Fock space

Given a single-particle matrix `h` on `Fin N`, this file defines its
second-quantized operator

`∑ i j, h i j • (c_i† c_j)`

on the finite Fock space `Finset (Fin N) → ℂ`.

The main result is that the one-particle sector of this operator is exactly
`h`: the embedding `ψ ↦ ∑ i, ψ i • |{i}>` intertwines the second-quantized
Hamiltonian with the single-particle matrix.  This is a finite-dimensional
statement; no thermodynamic limit or field-theoretic construction is involved.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Linearity of matrix-vector multiplication in a finite sum of matrices. -/
lemma sum_mulVec {ι m n : Type*} [Fintype ι] [Fintype n]
    (A : ι → Matrix m n ℂ) (v : n → ℂ) :
    (∑ i, A i) *ᵥ v = ∑ i, A i *ᵥ v := by
  change (Matrix.mulVec.addMonoidHomLeft v) (∑ i, A i) =
    ∑ i, (Matrix.mulVec.addMonoidHomLeft v) (A i)
  rw [map_sum]

/-- Linearity of matrix-vector multiplication in a finite sum of vectors. -/
lemma mulVec_sum {ι m n : Type*} [Fintype ι] [Fintype n]
    (A : Matrix m n ℂ) (v : ι → n → ℂ) :
    A *ᵥ (∑ i, v i) = ∑ i, A *ᵥ v i := by
  change A.mulVecLin (∑ i, v i) = ∑ i, A.mulVecLin (v i)
  rw [map_sum]

/-- Scalar multiplication of a matrix commutes with matrix-vector multiplication. -/
lemma smul_mulVec' {m n : Type*} [Fintype n]
    (a : ℂ) (A : Matrix m n ℂ) (v : n → ℂ) :
    (a • A) *ᵥ v = a • (A *ᵥ v) := by
  exact Matrix.smul_mulVec_assoc a A v

/-- Second quantization of a finite single-particle matrix. -/
def secondQuantized {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ) :
    Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ :=
  ∑ i, ∑ j, h i j • (fockCreate i * fockAnnihilate j)

/-- Embed a single-particle vector into the one-particle sector. -/
def oneParticleState {N : ℕ} (ψ : Fin N → ℂ) : NModeState N :=
  ∑ i, ψ i • fockBasis ({i} : Finset (Fin N))

/-- The sign of the empty occupation state is `1`. -/
lemma fockSign_empty {N : ℕ} (i : Fin N) :
    fockSign (∅ : Finset (Fin N)) i = 1 := by
  unfold fockSign
  simp

/-- The sign of a singleton at its own mode is `1`. -/
lemma fockSign_singleton {N : ℕ} (j : Fin N) :
    fockSign ({j} : Finset (Fin N)) j = 1 := by
  unfold fockSign
  have hfilter : ({j} : Finset (Fin N)).filter (fun k => k < j) = ∅ := by
    ext k
    simp
    omega
  rw [hfilter]
  simp

/-- `c_i† c_j` maps the one-particle state at `j` to the one-particle state at `i`. -/
lemma fockCreate_annihilate_singleton {N : ℕ} (i j : Fin N) :
    (fockCreate i * fockAnnihilate j) *ᵥ fockBasis ({j} : Finset (Fin N)) =
      fockBasis ({i} : Finset (Fin N)) := by
  rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
  rw [if_pos (by simp)]
  rw [fockSign_singleton, Finset.erase_singleton]
  simp [fockCreate_basis, fockSign_empty]

/-- `c_i† c_j` vanishes on one-particle states at a different mode. -/
lemma fockCreate_annihilate_basis {N : ℕ} (i j k : Fin N) :
    (fockCreate i * fockAnnihilate j) *ᵥ fockBasis ({k} : Finset (Fin N)) =
      if j = k then fockBasis ({i} : Finset (Fin N)) else 0 := by
  by_cases hjk : j = k
  · subst hjk
    simp [fockCreate_annihilate_singleton]
  · rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
    have hnot : j ∉ ({k} : Finset (Fin N)) := by
      simp [hjk]
    rw [if_neg hnot]
    simp [hjk]

/-- The second-quantized operator on a one-particle basis state. -/
lemma secondQuantized_basis {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ) (j : Fin N) :
    secondQuantized h *ᵥ fockBasis ({j} : Finset (Fin N)) =
      ∑ i, h i j • fockBasis ({i} : Finset (Fin N)) := by
  rw [secondQuantized]
  rw [sum_mulVec]
  simp_rw [sum_mulVec]
  simp_rw [smul_mulVec']
  simp_rw [fockCreate_annihilate_basis]
  simp [Finset.sum_ite_eq]

/-- `thm-second-quantized-one-particle`: the one-particle sector of the
second-quantized operator is the original single-particle matrix. -/
theorem secondQuantized_oneParticle {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ)
    (ψ : Fin N → ℂ) :
    secondQuantized h *ᵥ oneParticleState ψ =
      oneParticleState (h *ᵥ ψ) := by
  rw [oneParticleState]
  rw [mulVec_sum]
  simp_rw [Matrix.mulVec_smul]
  simp_rw [secondQuantized_basis]
  simp_rw [Finset.smul_sum]
  simp_rw [smul_smul]
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_smul]
  rw [oneParticleState]
  simp_rw [show ∀ i : Fin N, (h *ᵥ ψ) i = ∑ j, h i j * ψ j from fun i => rfl]
  apply Finset.sum_congr rfl
  intro i _
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- The one-particle embedding of a unit basis vector is the corresponding
Fock basis state. -/
lemma oneParticleState_single {N : ℕ} (i : Fin N) :
    oneParticleState (Pi.single i (1 : ℂ)) =
      fockBasis ({i} : Finset (Fin N)) := by
  rw [oneParticleState]
  rw [Finset.sum_eq_single i]
  · simp
  · intro b _ hbi
    simp [Pi.single_eq_of_ne hbi]
  · intro hi
    simp at hi

end LoomSciPhys
