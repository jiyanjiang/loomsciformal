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


/-- At `v = 0`, the odd-column entries outside the dimer partner vanish. -/
lemma sshChain_h_col_odd_zero (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M)
    (i : Fin (2 * M + 2)) (hi : i.val ≠ 2 * m + 2) :
    sshChainHamiltonian M 0 w i ⟨2 * m + 1, by omega⟩ = 0 := by
  by_cases h2 : i.val = 2 * m
  · simp [sshChainHamiltonian, Matrix.of_apply, h2]
  · simp [sshChainHamiltonian, Matrix.of_apply, h2, hi]
    omega

/-- At `v = 0`, the even-column entries outside the dimer partner vanish. -/
lemma sshChain_h_col_even_zero (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M)
    (i : Fin (2 * M + 2)) (hi : i.val ≠ 2 * m + 1) :
    sshChainHamiltonian M 0 w i ⟨2 * m + 2, by omega⟩ = 0 := by
  by_cases h3 : i.val = 2 * m + 3
  · simp [sshChainHamiltonian, Matrix.of_apply, h3]
  · simp [sshChainHamiltonian, Matrix.of_apply, h3, hi]

/-- The fully occupied dimer state. -/
def sshChainFockDimerFull (M : ℕ) (m : ℕ) (hm : m < M) :
    NModeState (2 * M + 2) :=
  fockBasis ({⟨2 * m + 1, by omega⟩, ⟨2 * m + 2, by omega⟩} :
    Finset (Fin (2 * M + 2)))

/-- `thm-ssh-chain-fock-dimer-full-zero`: the fully occupied dimer state is a
zero mode at `v = 0`. -/
theorem sshChain_fock_dimer_full_zero (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M) :
    sshChainFockHamiltonian M 0 w *ᵥ sshChainFockDimerFull M m hm = 0 := by
  unfold sshChainFockDimerFull
  rw [sshChainFockHamiltonian, secondQuantized]
  simp only [sum_mulVec, smul_mulVec']
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  by_cases hj : j ∈ ({⟨2 * m + 1, by omega⟩, ⟨2 * m + 2, by omega⟩} :
      Finset (Fin (2 * M + 2)))
  · have hj' : j = ⟨2 * m + 1, by omega⟩ ∨ j = ⟨2 * m + 2, by omega⟩ := by
      simpa using hj
    by_cases hi : i ∈ ({⟨2 * m + 1, by omega⟩, ⟨2 * m + 2, by omega⟩} :
        Finset (Fin (2 * M + 2)))
    · have hi' : i = ⟨2 * m + 1, by omega⟩ ∨ i = ⟨2 * m + 2, by omega⟩ := by
        simpa using hi
      by_cases hij : i = j
      · subst hij
        have hz : sshChainHamiltonian M 0 w i i = 0 := by
          simp [sshChainHamiltonian, Matrix.of_apply]
        rw [hz]
        simp
      · rcases hj' with rfl | rfl
        · rcases hi' with rfl | rfl
          · exact (hij rfl).elim
          · rw [fockCreate_annihilate_basis_of_ne
              (i := ⟨2 * m + 1, by omega⟩) (j := ⟨2 * m + 2, by omega⟩)]
            · simp
            · intro h
              exact hij (by simpa using h)
        · rcases hi' with rfl | rfl
          · rw [fockCreate_annihilate_basis_of_ne
              (i := ⟨2 * m + 2, by omega⟩) (j := ⟨2 * m + 1, by omega⟩)]
            · simp
            · intro h
              exact hij (by simpa using h)
          · exact (hij rfl).elim
    · have hz : sshChainHamiltonian M 0 w i j = 0 := by
        rcases hj' with rfl | rfl
        · apply sshChain_h_col_odd_zero M w m hm i
          intro h
          apply hi
          have hfin : i = ⟨2 * m + 2, by omega⟩ := Fin.ext h
          simp [hfin]
        · apply sshChain_h_col_even_zero M w m hm i
          intro h
          apply hi
          have hfin : i = ⟨2 * m + 1, by omega⟩ := Fin.ext h
          simp [hfin]
      rw [hz]
      simp
  · rw [← Matrix.mulVec_mulVec, fockAnnihilate_basis]
    simp [hj]


/-- `thm-ssh-chain-fock-dimer-block-spectrum`: the local dimer Fock block has
the complete spectrum `0,w,-w,0`. -/
theorem sshChain_fock_dimer_block_spectrum (M : ℕ) (w : ℂ) (m : ℕ) (hm : m < M) :
    sshChainFockHamiltonian M 0 w *ᵥ fockVacuumN = 0 ∧
      sshChainFockHamiltonian M 0 w *ᵥ sshChainFockDimerPlus M m hm =
        w • sshChainFockDimerPlus M m hm ∧
      sshChainFockHamiltonian M 0 w *ᵥ sshChainFockDimerMinus M m hm =
        (-w) • sshChainFockDimerMinus M m hm ∧
      sshChainFockHamiltonian M 0 w *ᵥ sshChainFockDimerFull M m hm = 0 := by
  constructor
  · exact sshChain_fock_vacuum_zero M 0 w
  constructor
  · exact sshChain_fock_dimer_plus_eigen M w m hm
  constructor
  · exact sshChain_fock_dimer_minus_eigen M w m hm
  · exact sshChain_fock_dimer_full_zero M w m hm

end LoomSciPhys
