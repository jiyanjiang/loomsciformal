import LoomSciPhys.SSHChainChiral

/-!
# Block structure and zero modes of the unified SSH chain

The unified chain Fock Hamiltonian preserves every total-number eigenspace.
The vacuum and the fully occupied state are zero modes for every `M`.

At `v = 0`, every Fock state supported only on the two edge sites is
annihilated by the Hamiltonian. In particular, the four edge-supported basis
states `|∅>`, `|{0}>`, `|{2M+1}>`, and `|{0,2M+1}>` are exact zero modes.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- `thm-ssh-chain-fock-number-sector`: the unified Fock Hamiltonian preserves
every eigenspace of the total number operator. -/
theorem sshChain_fock_preserves_number_sector (M : ℕ) (v w : ℂ) (k : ℂ)
    (ψ : NModeState (2 * M + 2))
    (hψ : totalNumber *ᵥ ψ = k • ψ) :
    totalNumber *ᵥ (sshChainFockHamiltonian M v w *ᵥ ψ) =
      k • (sshChainFockHamiltonian M v w *ᵥ ψ) := by
  rw [sshChainFockHamiltonian]
  exact secondQuantized_preserves_number_sector (sshChainHamiltonian M v w) k ψ hψ

/-- `thm-ssh-chain-fock-vacuum-zero`: the vacuum is a zero mode of the unified
chain Fock Hamiltonian. -/
theorem sshChain_fock_vacuum_zero (M : ℕ) (v w : ℂ) :
    sshChainFockHamiltonian M v w *ᵥ fockVacuumN = 0 := by
  rw [sshChainFockHamiltonian]
  exact secondQuantized_vacuum (sshChainHamiltonian M v w)

/-- `thm-ssh-chain-fock-full-zero`: the fully occupied state is a zero mode of
the unified chain Fock Hamiltonian. -/
theorem sshChain_fock_full_zero (M : ℕ) (v w : ℂ) :
    sshChainFockHamiltonian M v w *ᵥ
      fockBasis (Finset.univ : Finset (Fin (2 * M + 2))) = 0 := by
  rw [sshChainFockHamiltonian]
  apply secondQuantized_full
  intro i
  simp [sshChainHamiltonian, Matrix.of_apply]

/-- At `v = 0`, the column of `H` at either edge site is zero. -/
lemma sshChainHamiltonian_zero_of_edge_col (M : ℕ) (w : ℂ)
    (i j : Fin (2 * M + 2))
    (hj : j = 0 ∨ j = ⟨2 * M + 1, by omega⟩) :
    sshChainHamiltonian M 0 w i j = 0 := by
  rcases hj with rfl | rfl
  · simp [sshChainHamiltonian, Matrix.of_apply]
  · by_cases hi : i.val = 2 * M
    · simp [sshChainHamiltonian, Matrix.of_apply, hi]
    · have h2 : 2 * M + 1 + 1 ≠ i.val := by omega
      simp [sshChainHamiltonian, Matrix.of_apply, hi, h2]

/-- `thm-ssh-chain-fock-edge-subspace-zero`: at `v = 0`, every occupation basis
state supported only on the two edge sites is a zero mode. -/
theorem sshChain_fock_edge_subspace_zero (M : ℕ) (w : ℂ)
    (S : Finset (Fin (2 * M + 2)))
    (hS : ∀ i ∈ S, i = 0 ∨ i = ⟨2 * M + 1, by omega⟩) :
    sshChainFockHamiltonian M 0 w *ᵥ fockBasis S = 0 := by
  rw [sshChainFockHamiltonian, secondQuantized]
  simp only [sum_mulVec, smul_mulVec']
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  by_cases hjS : j ∈ S
  · have hedge : j = 0 ∨ j = ⟨2 * M + 1, by omega⟩ := hS j hjS
    rw [sshChainHamiltonian_zero_of_edge_col M w i j hedge]
    simp
  · rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
    simp [hjS]

/-- `thm-ssh-chain-fock-edge-zero-modes`: the four edge-supported basis states
are exact zero modes at `v = 0`. -/
theorem sshChain_fock_edge_zero_modes (M : ℕ) (w : ℂ) :
    sshChainFockHamiltonian M 0 w *ᵥ
        fockBasis (∅ : Finset (Fin (2 * M + 2))) = 0 ∧
      sshChainFockHamiltonian M 0 w *ᵥ
        fockBasis ({0} : Finset (Fin (2 * M + 2))) = 0 ∧
      sshChainFockHamiltonian M 0 w *ᵥ
        fockBasis ({⟨2 * M + 1, by omega⟩} : Finset (Fin (2 * M + 2))) = 0 ∧
      sshChainFockHamiltonian M 0 w *ᵥ
        fockBasis ({0, ⟨2 * M + 1, by omega⟩} :
          Finset (Fin (2 * M + 2))) = 0 := by
  constructor
  · apply sshChain_fock_edge_subspace_zero M w ∅
    intro i hi
    simp at hi
  constructor
  · apply sshChain_fock_edge_subspace_zero M w {0}
    intro i hi
    simp at hi
    exact Or.inl hi
  constructor
  · apply sshChain_fock_edge_subspace_zero M w {⟨2 * M + 1, by omega⟩}
    intro i hi
    simp at hi
    exact Or.inr hi
  · apply sshChain_fock_edge_subspace_zero M w {0, ⟨2 * M + 1, by omega⟩}
    intro i hi
    simp at hi
    rcases hi with rfl | rfl
    · exact Or.inl rfl
    · exact Or.inr rfl

end LoomSciPhys
