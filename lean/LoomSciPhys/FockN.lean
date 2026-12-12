
import Mathlib.Data.Complex.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic

/-!
# N-mode Fock space and CAR

This file defines the finite-dimensional Fock space of `N` spinless fermionic
modes, with occupation basis indexed by `Finset (Fin N)`. Creation and
annihilation operators carry the standard fermionic sign, and the canonical
anticommutation relations are proved for arbitrary `N`.

The construction is purely finite-dimensional. It does not define a
thermodynamic limit, a CAR C*-algebra, or a continuum field.
-/
open Matrix
noncomputable section
namespace LoomSciPhys
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false
abbrev NModeState (N : ℕ) := Finset (Fin N) → ℂ
def fockSign {N : ℕ} (S : Finset (Fin N)) (i : Fin N) : ℂ :=
  (-1 : ℂ) ^ (S.filter (fun j => j < i)).card
def fockCreate {N : ℕ} (i : Fin N) : Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ :=
  Matrix.of fun S T => if i ∉ T ∧ S = insert i T then fockSign T i else 0
def fockAnnihilate {N : ℕ} (i : Fin N) : Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ :=
  Matrix.of fun S T => if i ∈ T ∧ S = T.erase i then fockSign T i else 0
def fockBasis {N : ℕ} (S : Finset (Fin N)) : NModeState N := Pi.single S 1

lemma fockCreate_basis {N : ℕ} (i : Fin N) (S : Finset (Fin N)) :
    fockCreate i *ᵥ fockBasis S = if i ∉ S then fockSign S i • fockBasis (insert i S) else 0 := by
  ext U
  rw [Matrix.mulVec, Matrix.dotProduct]
  rw [Finset.sum_eq_single S]
  · by_cases hi : i ∉ S
    · by_cases hU : U = insert i S
      · subst hU
        simp [fockCreate, fockBasis, hi]
      · simp [fockCreate, fockBasis, hi, hU]
    · have hiS : i ∈ S := by simpa using hi
      simp [fockCreate, fockBasis, hiS]
  · intro b hb hbS
    simp [fockBasis, Pi.single_eq_of_ne hbS]
  · intro hS
    simp at hS

lemma fockAnnihilate_basis {N : ℕ} (i : Fin N) (S : Finset (Fin N)) :
    fockAnnihilate i *ᵥ fockBasis S = if i ∈ S then fockSign S i • fockBasis (S.erase i) else 0 := by
  ext U
  rw [Matrix.mulVec, Matrix.dotProduct]
  rw [Finset.sum_eq_single S]
  · by_cases hi : i ∈ S
    · by_cases hU : U = S.erase i
      · subst hU
        simp [fockAnnihilate, fockBasis, hi]
      · simp [fockAnnihilate, fockBasis, hi, hU]
    · simp [fockAnnihilate, fockBasis, hi]
  · intro b hb hbS
    simp [fockBasis, Pi.single_eq_of_ne hbS]
  · intro hS
    simp at hS

lemma fockAnnihilate_create_basis_of_ne {N : ℕ} {i j : Fin N} (hij : i ≠ j) (S : Finset (Fin N)) :
    (fockAnnihilate i * fockCreate j) *ᵥ fockBasis S =
      if j ∈ S then 0 else
        if i ∈ S then
          (fockSign S j * fockSign (insert j S) i) • fockBasis (insert j (S.erase i))
        else 0 := by
  rw [← Matrix.mulVec_mulVec, fockCreate_basis]
  by_cases hj : j ∈ S
  · simp [hj]
  · have hj' : j ∉ S := hj
    simp [hj']
    by_cases hi : i ∈ S
    · rw [Matrix.mulVec_smul, fockAnnihilate_basis]
      have hi_insert : i ∈ insert j S := by simp [hi]
      rw [if_pos hi_insert, Finset.erase_insert_of_ne hij.symm]
      rw [smul_smul]
      simp [hi]
    · rw [Matrix.mulVec_smul, fockAnnihilate_basis]
      have hi_insert : i ∉ insert j S := by simp [hi, hij]
      simp [hi_insert, hi]

lemma fockCreate_annihilate_basis_of_ne {N : ℕ} {i j : Fin N} (hij : i ≠ j) (S : Finset (Fin N)) :
    (fockCreate j * fockAnnihilate i) *ᵥ fockBasis S =
      if i ∈ S then
        if j ∈ S then 0 else
          (fockSign S i * fockSign (S.erase i) j) • fockBasis (insert j (S.erase i))
      else 0 := by
  rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
  by_cases hi : i ∈ S
  · simp [hi]
    by_cases hj : j ∈ S
    · have hj_erase : j ∈ S.erase i := by
        rw [Finset.mem_erase]
        exact ⟨Ne.symm hij, hj⟩
      rw [Matrix.mulVec_smul, fockCreate_basis]
      rw [if_neg (by simpa using hj_erase)]
      simp [hj]
    · have hj_erase : j ∉ S.erase i := by
        rw [Finset.mem_erase]
        exact fun h => hj h.2
      rw [Matrix.mulVec_smul, fockCreate_basis]
      rw [if_pos hj_erase]
      rw [smul_smul]
      simp [hj]
  · simp [hi]


lemma fockAnnihilate_create_basis_self {N : ℕ} (i : Fin N) (S : Finset (Fin N)) :
    (fockAnnihilate i * fockCreate i) *ᵥ fockBasis S =
      if i ∈ S then 0 else (fockSign S i * fockSign (insert i S) i) • fockBasis S := by
  rw [← Matrix.mulVec_mulVec, fockCreate_basis]
  by_cases hi : i ∈ S
  · simp [hi]
  · have hi' : i ∉ S := hi
    rw [if_neg hi]
    rw [if_pos hi']
    rw [Matrix.mulVec_smul, fockAnnihilate_basis]
    have hi_insert : i ∈ insert i S := by simp
    rw [if_pos hi_insert, Finset.erase_insert hi]
    rw [smul_smul]

lemma fockCreate_annihilate_basis_self {N : ℕ} (i : Fin N) (S : Finset (Fin N)) :
    (fockCreate i * fockAnnihilate i) *ᵥ fockBasis S =
      if i ∈ S then (fockSign S i * fockSign (S.erase i) i) • fockBasis S else 0 := by
  rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
  by_cases hi : i ∈ S
  · rw [if_pos hi]
    rw [Matrix.mulVec_smul, fockCreate_basis]
    have hi_erase : i ∉ S.erase i := Finset.not_mem_erase i S
    rw [if_pos hi_erase]
    rw [Finset.insert_erase hi]
    rw [smul_smul]
    rw [if_pos hi]
  · simp [hi]


lemma erase_erase_comm {N : ℕ} (S : Finset (Fin N)) (i j : Fin N) :
    (S.erase i).erase j = (S.erase j).erase i := by
  ext k
  simp only [Finset.mem_erase]
  tauto

lemma fockCreate_create_basis_of_ne {N : ℕ} {i j : Fin N} (hij : i ≠ j) (S : Finset (Fin N)) :
    (fockCreate i * fockCreate j) *ᵥ fockBasis S =
      if j ∈ S then 0 else
        if i ∈ S then 0 else
          (fockSign S j * fockSign (insert j S) i) • fockBasis (insert i (insert j S)) := by
  rw [← Matrix.mulVec_mulVec, fockCreate_basis]
  by_cases hj : j ∈ S
  · simp [hj]
  · have hj' : j ∉ S := hj
    rw [if_neg hj]
    rw [if_pos hj']
    rw [Matrix.mulVec_smul, fockCreate_basis]
    by_cases hi : i ∈ S
    · have hi_insert : i ∈ insert j S := by simp [hi]
      simp [hi_insert, hi]
    · have hi_insert : i ∉ insert j S := by
        rw [Finset.mem_insert]
        rintro (h | h)
        · exact hij h
        · exact hi h
      rw [if_pos hi_insert]
      rw [smul_smul]
      rw [if_neg hi]

lemma fockCreate_create_basis_self {N : ℕ} (i : Fin N) (S : Finset (Fin N)) :
    (fockCreate i * fockCreate i) *ᵥ fockBasis S = 0 := by
  rw [← Matrix.mulVec_mulVec, fockCreate_basis]
  by_cases hi : i ∈ S
  · simp [hi]
  · have hi' : i ∉ S := hi
    rw [if_pos hi']
    rw [Matrix.mulVec_smul, fockCreate_basis]
    have hi_insert : i ∈ insert i S := by simp
    simp [hi_insert]

lemma fockAnnihilate_annihilate_basis_of_ne {N : ℕ} {i j : Fin N} (hij : i ≠ j) (S : Finset (Fin N)) :
    (fockAnnihilate i * fockAnnihilate j) *ᵥ fockBasis S =
      if j ∈ S then
        if i ∈ S then
          (fockSign S j * fockSign (S.erase j) i) • fockBasis ((S.erase j).erase i)
        else 0
      else 0 := by
  rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
  by_cases hj : j ∈ S
  · rw [if_pos hj]
    rw [Matrix.mulVec_smul, fockAnnihilate_basis]
    by_cases hi : i ∈ S
    · have hi_erase : i ∈ S.erase j := by
        rw [Finset.mem_erase]
        exact ⟨hij, hi⟩
      rw [if_pos hi_erase]
      rw [smul_smul]
      rw [if_pos hj]
      simp [hi]
    · have hi_erase : i ∉ S.erase j := by
        rw [Finset.mem_erase]
        exact fun h => hi h.2
      rw [if_neg (by simpa using hi_erase)]
      simp [hi]
  · simp [hj]

lemma fockAnnihilate_annihilate_basis_self {N : ℕ} (i : Fin N) (S : Finset (Fin N)) :
    (fockAnnihilate i * fockAnnihilate i) *ᵥ fockBasis S = 0 := by
  rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
  by_cases hi : i ∈ S
  · rw [if_pos hi]
    rw [Matrix.mulVec_smul, fockAnnihilate_basis]
    have hi_erase : i ∉ S.erase i := Finset.not_mem_erase i S
    rw [if_neg (by simpa using hi_erase)]
    simp
  · simp [hi]


lemma ext_of_basis {N : ℕ} {M N' : Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ}
    (h : ∀ S, M *ᵥ fockBasis S = N' *ᵥ fockBasis S) : M = N' := by
  ext S T
  have hS : M S T = N' S T := by
    simpa [fockBasis] using congr_fun (h T) S
  exact hS

lemma fockSign_insert {N : ℕ} {S : Finset (Fin N)} {i j : Fin N} (h : j ∉ S) :
    fockSign (insert j S) i = fockSign S i * (if j < i then -1 else 1) := by
  unfold fockSign
  by_cases hji : j < i
  · have hf : (insert j S).filter (fun k => k < i) = insert j (S.filter (fun k => k < i)) := by
      rw [Finset.filter_insert]
      simp [hji]
    rw [hf]
    rw [Finset.card_insert_of_not_mem]
    · simp [hji, pow_succ]
    · simp [h]
  · have hf : (insert j S).filter (fun k => k < i) = S.filter (fun k => k < i) := by
      rw [Finset.filter_insert]
      simp [hji]
    rw [hf]
    simp [hji]

lemma fockSign_erase {N : ℕ} {S : Finset (Fin N)} {i j : Fin N} (h : i ∈ S) :
    fockSign (S.erase i) j = fockSign S j * (if i < j then -1 else 1) := by
  unfold fockSign
  by_cases hij : i < j
  · have hf : (S.erase i).filter (fun k => k < j) = (S.filter (fun k => k < j)).erase i := by
      ext k
      by_cases hk : k < j
      · by_cases hki : k = i
        · subst hki
          simp [hij]
        · simp [h, hk, hki]
      · simp [h, hk]
    have hmem : i ∈ S.filter (fun k => k < j) := by simp [h, hij]
    have hcard : (S.filter (fun k => k < j)).card = ((S.erase i).filter (fun k => k < j)).card + 1 := by
      rw [hf, Finset.card_erase_of_mem hmem]
      exact Nat.succ_pred_eq_of_pos (Finset.card_pos.mpr ⟨i, hmem⟩) |>.symm
    rw [hcard, pow_succ]
    simp [hij]
  · have hf : (S.erase i).filter (fun k => k < j) = S.filter (fun k => k < j) := by
      ext k
      by_cases hk : k < j
      · have hki : k ≠ i := by omega
        simp [h, hk, hki]
      · simp [h, hk]
    rw [hf]
    simp [hij]

lemma fockSign_erase_self {N : ℕ} {S : Finset (Fin N)} {i : Fin N} (h : i ∈ S) :
    fockSign (S.erase i) i = fockSign S i := by
  unfold fockSign
  have hcard : (S.erase i).filter (fun j => j < i) = S.filter (fun j => j < i) := by
    ext k
    by_cases hk : k = i
    · subst hk
      simp [lt_irrefl]
    · simp [h, hk]
  rw [hcard]

lemma fockSign_sq {N : ℕ} (S : Finset (Fin N)) (i : Fin N) :
    fockSign S i * fockSign S i = 1 := by
  unfold fockSign
  rw [← pow_add]
  have h : (S.filter (fun j => j < i)).card + (S.filter (fun j => j < i)).card =
      2 * (S.filter (fun j => j < i)).card := by omega
  rw [h]
  exact Even.neg_one_pow (even_two_mul _)

lemma fockSign_cross {N : ℕ} {S : Finset (Fin N)} {i j : Fin N}
    (hi : i ∈ S) (hj : j ∉ S) (hij : i ≠ j) :
    fockSign S j * fockSign (insert j S) i = - (fockSign S i * fockSign (S.erase i) j) := by
  rw [fockSign_insert hj, fockSign_erase hi]
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · simp [hlt, not_lt.mpr (le_of_lt hlt)]
    ring
  · simp [hgt, not_lt.mpr (le_of_lt hgt)]
    ring

lemma fockSign_create_pair {N : ℕ} {S : Finset (Fin N)} {i j : Fin N}
    (hi : i ∉ S) (hj : j ∉ S) (hij : i ≠ j) :
    fockSign S j * fockSign (insert j S) i = - (fockSign S i * fockSign (insert i S) j) := by
  rw [fockSign_insert hj, fockSign_insert hi]
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · simp [hlt, not_lt.mpr (le_of_lt hlt)]
    ring
  · simp [hgt, not_lt.mpr (le_of_lt hgt)]
    ring

lemma fockSign_annihilate_pair {N : ℕ} {S : Finset (Fin N)} {i j : Fin N}
    (hi : i ∈ S) (hj : j ∈ S) (hij : i ≠ j) :
    fockSign S j * fockSign (S.erase j) i = - (fockSign S i * fockSign (S.erase i) j) := by
  rw [fockSign_erase hj, fockSign_erase hi]
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · simp [hlt, not_lt.mpr (le_of_lt hlt)]
    ring
  · simp [hgt, not_lt.mpr (le_of_lt hgt)]
    ring

theorem car_creation_creation_n {N : ℕ} (i j : Fin N) :
    fockCreate i * fockCreate j + fockCreate j * fockCreate i = 0 := by
  apply ext_of_basis
  intro S
  by_cases hij : i = j
  · subst j
    rw [Matrix.add_mulVec, fockCreate_create_basis_self]
    simp
  · rw [Matrix.add_mulVec]
    by_cases hi : i ∈ S
    · rw [fockCreate_create_basis_of_ne hij, fockCreate_create_basis_of_ne (Ne.symm hij)]
      simp [hi]
    · by_cases hj : j ∈ S
      · rw [fockCreate_create_basis_of_ne hij, fockCreate_create_basis_of_ne (Ne.symm hij)]
        simp [hi, hj]
      · rw [fockCreate_create_basis_of_ne hij, fockCreate_create_basis_of_ne (Ne.symm hij)]
        have hcomm : insert i (insert j S) = insert j (insert i S) := by
          ext k
          simp [or_comm, or_left_comm, or_assoc]
        have hsign := fockSign_create_pair hi hj hij
        simp [hi, hj]
        rw [hcomm, ← add_smul, hsign]
        simp

theorem car_annihilation_annihilation_n {N : ℕ} (i j : Fin N) :
    fockAnnihilate i * fockAnnihilate j + fockAnnihilate j * fockAnnihilate i = 0 := by
  apply ext_of_basis
  intro S
  by_cases hij : i = j
  · subst j
    rw [Matrix.add_mulVec, fockAnnihilate_annihilate_basis_self]
    simp
  · rw [Matrix.add_mulVec]
    by_cases hj : j ∈ S
    · by_cases hi : i ∈ S
      · rw [fockAnnihilate_annihilate_basis_of_ne hij, fockAnnihilate_annihilate_basis_of_ne (Ne.symm hij)]
        have hcomm : (S.erase j).erase i = (S.erase i).erase j := (erase_erase_comm S i j).symm
        have hsign := fockSign_annihilate_pair hi hj hij
        simp [hi, hj]
        rw [hcomm, ← add_smul, hsign]
        simp
      · rw [fockAnnihilate_annihilate_basis_of_ne hij, fockAnnihilate_annihilate_basis_of_ne (Ne.symm hij)]
        simp [hi, hj]
    · rw [fockAnnihilate_annihilate_basis_of_ne hij, fockAnnihilate_annihilate_basis_of_ne (Ne.symm hij)]
      simp [hj]

theorem car_creation_annihilation_n {N : ℕ} (i j : Fin N) :
    fockAnnihilate i * fockCreate j + fockCreate j * fockAnnihilate i = if i = j then 1 else 0 := by
  apply ext_of_basis
  intro S
  by_cases hij : i = j
  · subst j
    rw [Matrix.add_mulVec, fockAnnihilate_create_basis_self, fockCreate_annihilate_basis_self]
    by_cases hi : i ∈ S
    · rw [if_pos hi] at *
      rw [if_pos hi]
      have hs : fockSign (S.erase i) i = fockSign S i := fockSign_erase_self hi
      rw [hs, fockSign_sq]
      simp [hi]
    · have hi' : i ∉ S := hi
      rw [if_neg hi] at *
      have hs : fockSign (insert i S) i = fockSign S i := by
        simpa using fockSign_insert (S := S) (i := i) (j := i) hi'
      rw [hs, fockSign_sq]
      simp [hi]
  · rw [Matrix.add_mulVec]
    simp [hij]
    by_cases hj : j ∈ S
    · rw [fockAnnihilate_create_basis_of_ne hij, fockCreate_annihilate_basis_of_ne hij]
      simp [hj]
    · by_cases hi : i ∈ S
      · rw [fockAnnihilate_create_basis_of_ne hij, fockCreate_annihilate_basis_of_ne hij]
        have hsign := fockSign_cross hi hj hij
        simp [hi, hj]
        rw [← add_smul, hsign]
        simp
      · rw [fockAnnihilate_create_basis_of_ne hij, fockCreate_annihilate_basis_of_ne hij]
        simp [hi]


def fockVacuumN {N : ℕ} : NModeState N := fockBasis ∅

theorem vacuum_annihilated_n {N : ℕ} (i : Fin N) :
    fockAnnihilate i *ᵥ fockVacuumN = 0 := by
  simp [fockVacuumN, fockAnnihilate_basis]

def fockNumber {N : ℕ} (i : Fin N) : Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ :=
  Matrix.diagonal fun S => if i ∈ S then 1 else 0

theorem number_operators_n {N : ℕ} (i : Fin N) :
    fockCreate i * fockAnnihilate i = fockNumber i := by
  apply ext_of_basis
  intro S
  rw [fockCreate_annihilate_basis_self]
  by_cases hi : i ∈ S
  · rw [if_pos hi]
    have hs : fockSign (S.erase i) i = fockSign S i := fockSign_erase_self hi
    rw [hs, fockSign_sq]
    rw [fockNumber, fockBasis, Matrix.diagonal_mulVec_single]
    simp [hi]
  · rw [if_neg hi]
    rw [fockNumber, fockBasis, Matrix.diagonal_mulVec_single]
    simp [hi]

theorem fock_dimension_n (N : ℕ) :
    Fintype.card (Finset (Fin N)) = 2 ^ N := by
  rw [Fintype.card_finset, Fintype.card_fin]

end LoomSciPhys