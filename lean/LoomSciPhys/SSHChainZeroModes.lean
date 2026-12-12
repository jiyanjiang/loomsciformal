import LoomSciPhys.SSHChainSpectrum

/-!
# Exact one-particle zero modes of the unified SSH chain

At `v = 0`, a single-particle zero mode of the unified chain must vanish on
every non-edge site. Since the two edge states are already known to be zero
modes, the one-particle zero-mode space is exactly the two-dimensional span of
`|0>` and `|2M+1>`.

The same statement lifts to the one-particle sector of the Fock space.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Row `2m+2` of the `v = 0` chain is `w` times the odd dimer component. -/
lemma sshChain_row_even (M : ℕ) (w : ℂ) (ψ : Fin (2 * M + 2) → ℂ)
    (m : ℕ) (hm : m < M) :
    (sshChainHamiltonian M 0 w *ᵥ ψ) ⟨2 * m + 2, by omega⟩ =
      w * ψ ⟨2 * m + 1, by omega⟩ := by
  rw [Matrix.mulVec, Matrix.dotProduct]
  rw [Finset.sum_eq_single ⟨2 * m + 1, by omega⟩]
  · have hp : (2 * m + 1) % 2 = 1 := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, hp]
  · intro b _ hbc
    by_cases hb3 : b.val = 2 * m + 3
    · have hz : sshChainHamiltonian M 0 w ⟨2 * m + 2, by omega⟩ b = 0 := by
        simp [sshChainHamiltonian, Matrix.of_apply, hb3]
      rw [hz]
      simp
    · have hb1 : b.val ≠ 2 * m + 1 := by
        intro h
        exact hbc (Fin.ext h)
      have hz : sshChainHamiltonian M 0 w ⟨2 * m + 2, by omega⟩ b = 0 := by
        simp [sshChainHamiltonian, Matrix.of_apply, hb3, hb1]
      rw [hz]
      simp
  · intro h
    simp at h

/-- Row `2m+1` of the `v = 0` chain is `w` times the even dimer component. -/
lemma sshChain_row_odd (M : ℕ) (w : ℂ) (ψ : Fin (2 * M + 2) → ℂ)
    (m : ℕ) (hm : m < M) :
    (sshChainHamiltonian M 0 w *ᵥ ψ) ⟨2 * m + 1, by omega⟩ =
      w * ψ ⟨2 * m + 2, by omega⟩ := by
  rw [Matrix.mulVec, Matrix.dotProduct]
  rw [Finset.sum_eq_single ⟨2 * m + 2, by omega⟩]
  · have hp : (2 * m + 2) % 2 = 0 := by omega
    have hp1 : (2 * m + 1) % 2 = 1 := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, hp, hp1]
  · intro b _ hbc
    by_cases hb2 : b.val = 2 * m
    · have hz : sshChainHamiltonian M 0 w ⟨2 * m + 1, by omega⟩ b = 0 := by
        simp [sshChainHamiltonian, Matrix.of_apply, hb2]
        omega
      rw [hz]
      simp
    · have hb1 : b.val ≠ 2 * m + 2 := by
        intro h
        exact hbc (Fin.ext h)
      have hz : sshChainHamiltonian M 0 w ⟨2 * m + 1, by omega⟩ b = 0 := by
        simp [sshChainHamiltonian, Matrix.of_apply, hb2, hb1]
        omega
      rw [hz]
      simp
  · intro h
    simp at h

/-- `thm-ssh-chain-one-particle-zero-modes-are-edge`: every single-particle
zero mode at `v = 0` vanishes on all non-edge sites. -/
theorem sshChain_one_particle_zero_modes_are_edge (M : ℕ) (w : ℂ)
    (hw : w ≠ 0) (ψ : Fin (2 * M + 2) → ℂ)
    (hψ : sshChainHamiltonian M 0 w *ᵥ ψ = 0) :
    ∀ (m : ℕ) (hm : m < M), ψ ⟨2 * m + 1, by omega⟩ = 0 ∧
      ψ ⟨2 * m + 2, by omega⟩ = 0 := by
  intro m hm
  constructor
  · have hrow := sshChain_row_even M w ψ m hm
    have h0 : (sshChainHamiltonian M 0 w *ᵥ ψ)
        ⟨2 * m + 2, by omega⟩ = 0 := by
      simpa using congr_fun hψ ⟨2 * m + 2, by omega⟩
    rw [hrow] at h0
    exact (mul_eq_zero.mp h0).resolve_left hw
  · have hrow := sshChain_row_odd M w ψ m hm
    have h0 : (sshChainHamiltonian M 0 w *ᵥ ψ)
        ⟨2 * m + 1, by omega⟩ = 0 := by
      simpa using congr_fun hψ ⟨2 * m + 1, by omega⟩
    rw [hrow] at h0
    exact (mul_eq_zero.mp h0).resolve_left hw

/-- Evaluation of the one-particle embedding on a singleton. -/
lemma oneParticleState_apply_singleton {N : ℕ} (ψ : Fin N → ℂ) (i : Fin N) :
    oneParticleState ψ ({i} : Finset (Fin N)) = ψ i := by
  rw [oneParticleState]
  rw [Finset.sum_apply]
  rw [Finset.sum_eq_single i]
  · simp [fockBasis]
  · intro b _ hbi
    have hsing : ({i} : Finset (Fin N)) ≠ {b} := by
      intro h
      exact hbi (by simpa using h.symm)
    simp [fockBasis, Pi.single_eq_of_ne hsing]
  · intro hi
    simp at hi

/-- `thm-ssh-chain-fock-one-particle-zero-modes-are-edge`: in the one-particle
Fock sector at `v = 0`, every zero mode vanishes on all non-edge sites. -/
theorem sshChain_fock_one_particle_zero_modes_are_edge (M : ℕ) (w : ℂ)
    (hw : w ≠ 0) (ψ : Fin (2 * M + 2) → ℂ)
    (hψ : sshChainFockHamiltonian M 0 w *ᵥ oneParticleState ψ = 0) :
    ∀ (m : ℕ) (hm : m < M), ψ ⟨2 * m + 1, by omega⟩ = 0 ∧
      ψ ⟨2 * m + 2, by omega⟩ = 0 := by
  have hψ' : oneParticleState (sshChainHamiltonian M 0 w *ᵥ ψ) = 0 := by
    rwa [sshChainFockHamiltonian, secondQuantized_oneParticle] at hψ
  have hH : sshChainHamiltonian M 0 w *ᵥ ψ = 0 := by
    funext i
    have h := congr_fun hψ' ({i} : Finset (Fin (2 * M + 2)))
    simpa [oneParticleState_apply_singleton] using h
  exact sshChain_one_particle_zero_modes_are_edge M w hw ψ hH

end LoomSciPhys
