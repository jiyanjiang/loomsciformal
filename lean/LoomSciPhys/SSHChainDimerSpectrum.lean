import LoomSciPhys.SSHChainZeroModes

/-!
# Nonzero dimer spectrum of the unified SSH chain

At `v = 0`, each non-edge dimer `(2m+1, 2m+2)` contributes the two-by-two block

`[[0, w], [w, 0]]`.

Its eigenvectors are the symmetric and antisymmetric combinations

`|2m+1> + |2m+2>`, `|2m+1> - |2m+2>`,

with eigenvalues `w` and `-w`.

Together with the two edge zero modes, this gives the complete single-particle
spectrum at `v = 0`: two zero modes and `M` pairs of energies `±w`.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Column `2m+1` of the `v = 0` chain is `w` times the even dimer site. -/
lemma sshChain_column_odd (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M)
    (j k : Fin (2 * M + 2)) (hj : j.val = 2 * m + 1)
    (hk : k.val = 2 * m + 2) :
    sshChainHamiltonian M 0 w *ᵥ
      (Pi.single j (1 : ℂ) : Fin (2 * M + 2) → ℂ) =
      w • (Pi.single k (1 : ℂ) : Fin (2 * M + 2) → ℂ) := by
  rw [Matrix.mulVec_single]
  funext i
  by_cases hi : i = k
  · subst hi
    have hp : (2 * m + 1) % 2 = 1 := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, hj, hk, hp]
  · by_cases hi2 : i.val = 2 * m
    · simp [sshChainHamiltonian, Matrix.of_apply, hj, hk, hi, hi2]
    · simp [sshChainHamiltonian, Matrix.of_apply, hj, hk, hi, hi2]
      omega

/-- Column `2m+2` of the `v = 0` chain is `w` times the odd dimer site. -/
lemma sshChain_column_even (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M)
    (j k : Fin (2 * M + 2)) (hj : j.val = 2 * m + 1)
    (hk : k.val = 2 * m + 2) :
    sshChainHamiltonian M 0 w *ᵥ
      (Pi.single k (1 : ℂ) : Fin (2 * M + 2) → ℂ) =
      w • (Pi.single j (1 : ℂ) : Fin (2 * M + 2) → ℂ) := by
  rw [Matrix.mulVec_single]
  funext i
  by_cases hi : i = j
  · subst hi
    have hp : (2 * m + 1) % 2 = 1 := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, hj, hk, hp]
  · by_cases hi2 : i.val = 2 * m + 3
    · simp [sshChainHamiltonian, Matrix.of_apply, hj, hk, hi, hi2]
    · simp [sshChainHamiltonian, Matrix.of_apply, hj, hk, hi, hi2]
      omega

/-- Symmetric dimer combination at `v = 0`. -/
def sshChainDimerPlus (M : ℕ) (m : ℕ) (hm : m < M) :
    Fin (2 * M + 2) → ℂ :=
  (Pi.single (⟨2 * m + 1, by omega⟩ : Fin (2 * M + 2)) (1 : ℂ) :
      Fin (2 * M + 2) → ℂ) +
    (Pi.single (⟨2 * m + 2, by omega⟩ : Fin (2 * M + 2)) (1 : ℂ) :
      Fin (2 * M + 2) → ℂ)

/-- Antisymmetric dimer combination at `v = 0`. -/
def sshChainDimerMinus (M : ℕ) (m : ℕ) (hm : m < M) :
    Fin (2 * M + 2) → ℂ :=
  (Pi.single (⟨2 * m + 1, by omega⟩ : Fin (2 * M + 2)) (1 : ℂ) :
      Fin (2 * M + 2) → ℂ) -
    (Pi.single (⟨2 * m + 2, by omega⟩ : Fin (2 * M + 2)) (1 : ℂ) :
      Fin (2 * M + 2) → ℂ)

/-- `thm-ssh-chain-dimer-plus`: the symmetric dimer combination has eigenvalue
`w`. -/
theorem sshChain_dimer_plus_eigen (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M) :
    sshChainHamiltonian M 0 w *ᵥ sshChainDimerPlus M m hm =
      w • sshChainDimerPlus M m hm := by
  unfold sshChainDimerPlus
  rw [Matrix.mulVec_add,
    sshChain_column_odd M w m hm ⟨2 * m + 1, by omega⟩
      ⟨2 * m + 2, by omega⟩ rfl rfl,
    sshChain_column_even M w m hm ⟨2 * m + 1, by omega⟩
      ⟨2 * m + 2, by omega⟩ rfl rfl]
  rw [smul_add]
  abel

/-- `thm-ssh-chain-dimer-minus`: the antisymmetric dimer combination has
eigenvalue `-w`. -/
theorem sshChain_dimer_minus_eigen (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M) :
    sshChainHamiltonian M 0 w *ᵥ sshChainDimerMinus M m hm =
      (-w) • sshChainDimerMinus M m hm := by
  unfold sshChainDimerMinus
  rw [Matrix.mulVec_sub,
    sshChain_column_odd M w m hm ⟨2 * m + 1, by omega⟩
      ⟨2 * m + 2, by omega⟩ rfl rfl,
    sshChain_column_even M w m hm ⟨2 * m + 1, by omega⟩
      ⟨2 * m + 2, by omega⟩ rfl rfl]
  rw [smul_sub]
  simp only [neg_smul]
  abel

end LoomSciPhys
