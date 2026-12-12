import LoomSciPhys.SSHChainDimerSpectrum

/-!
# Fock one-particle dimer spectrum

The symmetric and antisymmetric dimer combinations lift to one-particle Fock
states. They are eigenstates of the second-quantized Hamiltonian at `v = 0`
with energies `w` and `-w`.

These are the first nontrivial tensor-product factors of the many-body
spectrum: the local dimer Fock block has the one-particle eigenvalues `±w`.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- The one-particle embedding is linear in the single-particle vector. -/
lemma oneParticleState_smul {N : ℕ} (a : ℂ) (ψ : Fin N → ℂ) :
    oneParticleState (a • ψ) = a • oneParticleState ψ := by
  unfold oneParticleState
  simp [Finset.smul_sum, smul_smul]

/-- Fock lift of the symmetric dimer combination. -/
def sshChainFockDimerPlus (M : ℕ) (m : ℕ) (hm : m < M) :
    NModeState (2 * M + 2) :=
  oneParticleState (sshChainDimerPlus M m hm)

/-- Fock lift of the antisymmetric dimer combination. -/
def sshChainFockDimerMinus (M : ℕ) (m : ℕ) (hm : m < M) :
    NModeState (2 * M + 2) :=
  oneParticleState (sshChainDimerMinus M m hm)

/-- `thm-ssh-chain-fock-dimer-plus`: the Fock symmetric dimer state has energy
`w`. -/
theorem sshChain_fock_dimer_plus_eigen (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M) :
    sshChainFockHamiltonian M 0 w *ᵥ sshChainFockDimerPlus M m hm =
      w • sshChainFockDimerPlus M m hm := by
  unfold sshChainFockDimerPlus
  rw [sshChainFockHamiltonian, secondQuantized_oneParticle,
    sshChain_dimer_plus_eigen, oneParticleState_smul]

/-- `thm-ssh-chain-fock-dimer-minus`: the Fock antisymmetric dimer state has
energy `-w`. -/
theorem sshChain_fock_dimer_minus_eigen (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M) :
    sshChainFockHamiltonian M 0 w *ᵥ sshChainFockDimerMinus M m hm =
      (-w) • sshChainFockDimerMinus M m hm := by
  unfold sshChainFockDimerMinus
  rw [sshChainFockHamiltonian, secondQuantized_oneParticle,
    sshChain_dimer_minus_eigen, oneParticleState_smul]

end LoomSciPhys
