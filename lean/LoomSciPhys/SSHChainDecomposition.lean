import LoomSciPhys.SSHChainGlobalZero
open Matrix
noncomputable section
namespace LoomSciPhys
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

def IsDimerPair (M : ℕ) (i j : Fin (2 * M + 2)) : Prop :=
  ∃ m : Fin M,
    (i.val = 2 * m.val + 1 ∧ j.val = 2 * m.val + 2) ∨
    (i.val = 2 * m.val + 2 ∧ j.val = 2 * m.val + 1)

def sshChainLocalDimer (M : ℕ) (m : Fin M) (w : ℂ) :
    Matrix (Fin (2 * M + 2)) (Fin (2 * M + 2)) ℂ :=
  Matrix.of fun i j =>
    if (i.val = 2 * m.val + 1 ∧ j.val = 2 * m.val + 2) ∨
       (i.val = 2 * m.val + 2 ∧ j.val = 2 * m.val + 1) then w else 0

lemma sshChain_v0_apply_of_pair (M : ℕ) (w : ℂ) (i j : Fin (2 * M + 2))
    (h : IsDimerPair M i j) :
    sshChainHamiltonian M 0 w i j = w := by
  rcases h with ⟨m, hm⟩
  rcases hm with ⟨hi, hj⟩ | ⟨hi, hj⟩
  · have hi' : i = ⟨2 * m.val + 1, by omega⟩ := Fin.ext hi
    have hj' : j = ⟨2 * m.val + 2, by omega⟩ := Fin.ext hj
    rw [hi', hj']
    have hp : (2 * m.val + 1) % 2 = 1 := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, hp]
  · have hi' : i = ⟨2 * m.val + 2, by omega⟩ := Fin.ext hi
    have hj' : j = ⟨2 * m.val + 1, by omega⟩ := Fin.ext hj
    rw [hi', hj']
    have hp : (2 * m.val + 1) % 2 = 1 := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, hp]

lemma sshChain_v0_apply_of_not_pair (M : ℕ) (w : ℂ) (i j : Fin (2 * M + 2))
    (h : ¬ IsDimerPair M i j) :
    sshChainHamiltonian M 0 w i j = 0 := by
  by_contra hne
  rcases sshChain_v0_support M w i j hne with ⟨m, hm, hpair⟩
  exact h ⟨⟨m, hm⟩, hpair⟩

/-- `thm-ssh-chain-hamiltonian-v0-decomposition`: at `v = 0`, the single-particle
Hamiltonian is the sum of its local dimer blocks. -/
theorem sshChain_hamiltonian_v0_decomp (M : ℕ) (w : ℂ) :
    sshChainHamiltonian M 0 w = ∑ m : Fin M, sshChainLocalDimer M m w := by
  ext i j
  by_cases h : IsDimerPair M i j
  · rw [sshChain_v0_apply_of_pair M w i j h]
    rw [Finset.sum_apply, Finset.sum_apply]
    rcases h with ⟨m, hm⟩
    rw [Finset.sum_eq_single m]
    · simp [sshChainLocalDimer, Matrix.of_apply, hm]
    · intro m' _ hm'ne
      have hnot : ¬ ((i.val = 2 * m'.val + 1 ∧ j.val = 2 * m'.val + 2) ∨
          (i.val = 2 * m'.val + 2 ∧ j.val = 2 * m'.val + 1)) := by
        rintro (⟨hi,hj⟩ | ⟨hi,hj⟩)
        · apply hm'ne
          apply Fin.ext
          rcases hm with ⟨hi0,hj0⟩ | ⟨hi0,hj0⟩ <;> omega
        · apply hm'ne
          apply Fin.ext
          rcases hm with ⟨hi0,hj0⟩ | ⟨hi0,hj0⟩ <;> omega
      simp [sshChainLocalDimer, Matrix.of_apply, hnot]
    · intro hnot
      exact False.elim (hnot (Finset.mem_univ m))
  · rw [sshChain_v0_apply_of_not_pair M w i j h]
    rw [Finset.sum_apply, Finset.sum_apply]
    symm
    apply Finset.sum_eq_zero
    intro m _
    have hnot : ¬ ((i.val = 2 * m.val + 1 ∧ j.val = 2 * m.val + 2) ∨
        (i.val = 2 * m.val + 2 ∧ j.val = 2 * m.val + 1)) := by
      intro hp
      exact h ⟨m, hp⟩
    simp [sshChainLocalDimer, Matrix.of_apply, hnot]

lemma secondQuantized_sum {ι : Type*} [Fintype ι] {N : ℕ}
    (h : ι → Matrix (Fin N) (Fin N) ℂ) :
    secondQuantized (∑ i, h i) = ∑ i, secondQuantized (h i) := by
  ext S T
  simp only [secondQuantized, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
  simp_rw [Finset.sum_mul]
  calc
    (∑ x : Fin N, ∑ y : Fin N, ∑ i : ι,
        h i x y * (fockCreate x * fockAnnihilate y) S T)
        = ∑ x : Fin N, ∑ i : ι, ∑ y : Fin N,
            h i x y * (fockCreate x * fockAnnihilate y) S T := by
          apply Finset.sum_congr rfl
          intro x _
          rw [Finset.sum_comm]
    _ = ∑ i : ι, ∑ x : Fin N, ∑ y : Fin N,
            h i x y * (fockCreate x * fockAnnihilate y) S T := by
          rw [Finset.sum_comm]

/-- `thm-ssh-chain-fock-hamiltonian-v0-decomposition`: the Fock Hamiltonian at
`v = 0` is the sum of the local dimer Fock lifts. -/
theorem sshChain_fock_hamiltonian_v0_decomp (M : ℕ) (w : ℂ) :
    sshChainFockHamiltonian M 0 w =
      ∑ m : Fin M, secondQuantized (sshChainLocalDimer M m w) := by
  rw [sshChainFockHamiltonian, sshChain_hamiltonian_v0_decomp]
  exact secondQuantized_sum (fun m : Fin M => sshChainLocalDimer M m w)

end LoomSciPhys
