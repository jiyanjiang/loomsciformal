import LoomSciPhys.SSHChainFockDimer
open Matrix
noncomputable section
namespace LoomSciPhys
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

lemma sshChain_v0_support (M : ℕ) (w : ℂ)
    (i j : Fin (2 * M + 2))
    (h : sshChainHamiltonian M 0 w i j ≠ 0) :
    ∃ m, m < M ∧
      ((i.val = 2 * m + 1 ∧ j.val = 2 * m + 2) ∨
       (i.val = 2 * m + 2 ∧ j.val = 2 * m + 1)) := by
  by_cases h1 : i.val + 1 = j.val
  · by_cases hi : i.val % 2 = 0
    · exfalso
      apply h
      simp [sshChainHamiltonian, Matrix.of_apply, h1, hi]
    · have hi1 : i.val % 2 = 1 := by omega
      let m := i.val / 2
      have hmval : i.val = 2 * m + 1 := by
        have h2 := Nat.two_mul_odd_div_two hi1
        dsimp [m]
        omega
      have hjval : j.val = 2 * m + 2 := by omega
      have hm : m < M := by omega
      exact ⟨m, hm, Or.inl ⟨hmval, hjval⟩⟩
  · by_cases h2 : j.val + 1 = i.val
    · by_cases hj : j.val % 2 = 0
      · exfalso
        apply h
        simp [sshChainHamiltonian, Matrix.of_apply, h1, h2, hj]
      · have hj1 : j.val % 2 = 1 := by omega
        let m := j.val / 2
        have hmval : j.val = 2 * m + 1 := by
          have h2' := Nat.two_mul_odd_div_two hj1
          dsimp [m]
          omega
        have hival : i.val = 2 * m + 2 := by omega
        have hm : m < M := by omega
        exact ⟨m, hm, Or.inr ⟨hival, hmval⟩⟩
    · exfalso
      apply h
      simp [sshChainHamiltonian, Matrix.of_apply, h1, h2]

lemma fockCreate_annihilate_basis_of_mem_both {N : ℕ} {S : Finset (Fin N)}
    {i j : Fin N} (hij : i ≠ j) (hi : i ∈ S) (hj : j ∈ S) :
    (fockCreate i * fockAnnihilate j) *ᵥ fockBasis S = 0 := by
  rw [fockCreate_annihilate_basis_of_ne (i := j) (j := i) hij.symm]
  simp [hi, hj]

def DimerClosed (M : ℕ) (S : Finset (Fin (2 * M + 2))) : Prop :=
  ∀ m (hm : m < M),
    ((⟨2 * m + 1, by omega⟩ : Fin (2 * M + 2)) ∈ S ↔
      (⟨2 * m + 2, by omega⟩ : Fin (2 * M + 2)) ∈ S)

/-- `thm-ssh-chain-fock-dimer-closed-zero`: at `v = 0`, every occupation state
that is a union of complete dimers plus arbitrary edge occupations is a zero
mode. -/
theorem sshChain_fock_dimer_closed_zero (M : ℕ) (w : ℂ)
    (S : Finset (Fin (2 * M + 2))) (hS : DimerClosed M S) :
    sshChainFockHamiltonian M 0 w *ᵥ fockBasis S = 0 := by
  rw [sshChainFockHamiltonian, secondQuantized]
  simp only [sum_mulVec, smul_mulVec']
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  by_cases hH : sshChainHamiltonian M 0 w i j = 0
  · rw [hH]
    simp
  · have hsup := sshChain_v0_support M w i j hH
    rcases hsup with ⟨m, hm, hcase⟩
    by_cases hjS : j ∈ S
    · have hiS : i ∈ S := by
        rcases hcase with ⟨hi, hj⟩ | ⟨hi, hj⟩
        · have hiff := hS m hm
          have hi_eq : i = ⟨2 * m + 1, by omega⟩ := Fin.ext hi
          have hj_eq : j = ⟨2 * m + 2, by omega⟩ := Fin.ext hj
          rw [hi_eq]
          exact hiff.mpr (by simpa [hj_eq] using hjS)
        · have hiff := hS m hm
          have hi_eq : i = ⟨2 * m + 2, by omega⟩ := Fin.ext hi
          have hj_eq : j = ⟨2 * m + 1, by omega⟩ := Fin.ext hj
          rw [hi_eq]
          exact hiff.mp (by simpa [hj_eq] using hjS)
      have hij : i ≠ j := by
        rcases hcase with ⟨hi, hj⟩ | ⟨hi, hj⟩
        · intro h; have := congrArg Fin.val h; omega
        · intro h; have := congrArg Fin.val h; omega
      rw [fockCreate_annihilate_basis_of_mem_both hij hiS hjS]
      simp
    · rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
      simp [hjS]

end LoomSciPhys
