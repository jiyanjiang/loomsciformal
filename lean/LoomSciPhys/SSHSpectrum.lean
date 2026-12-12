import LoomSciPhys.SSHChiral
import Mathlib.Data.Fintype.Powerset

/-!
# Particle-number sectors and elementary zero modes of the SSH Fock Hamiltonian

The total number operator commutes with the second-quantized SSH Hamiltonian,
so every eigenspace of the number operator is invariant.  This gives the
finite many-body block decomposition by particle number.

The vacuum and the fully occupied state are exact zero modes for the SSH
Hamiltonian, because the single-particle matrix has zero diagonal and the
fermionic bilinears cannot move a particle out of the full state.

The dimension of the `k`-particle sector is `Nat.choose 4 k`, i.e.
`1, 4, 6, 4, 1` for `k = 0, 1, 2, 3, 4`.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- `thm-second-quantized-number-sector`: second quantization preserves every
eigenspace of the total number operator. -/
lemma secondQuantized_preserves_number_sector {N : ℕ}
    (h : Matrix (Fin N) (Fin N) ℂ) (k : ℂ) (ψ : NModeState N)
    (hψ : totalNumber *ᵥ ψ = k • ψ) :
    totalNumber *ᵥ (secondQuantized h *ᵥ ψ) =
      k • (secondQuantized h *ᵥ ψ) := by
  have hcomm := secondQuantized_number_conservation h
  calc
    totalNumber *ᵥ (secondQuantized h *ᵥ ψ)
        = (totalNumber * secondQuantized h) *ᵥ ψ := by
          rw [Matrix.mulVec_mulVec]
    _ = (secondQuantized h * totalNumber) *ᵥ ψ := by rw [hcomm]
    _ = secondQuantized h *ᵥ (totalNumber *ᵥ ψ) := by
          rw [← Matrix.mulVec_mulVec]
    _ = secondQuantized h *ᵥ (k • ψ) := by rw [hψ]
    _ = k • (secondQuantized h *ᵥ ψ) := by
          rw [Matrix.mulVec_smul]

/-- The Fock vacuum is annihilated by every finite second-quantized operator. -/
lemma secondQuantized_vacuum {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ) :
    secondQuantized h *ᵥ fockVacuumN = 0 := by
  rw [secondQuantized, fockVacuumN]
  simp [sum_mulVec, smul_mulVec', ← Matrix.mulVec_mulVec,
    fockAnnihilate_basis]

/-- If the single-particle matrix has zero diagonal, the fully occupied Fock
state is annihilated by the second-quantized operator. -/
lemma secondQuantized_full {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ)
    (hdiag : ∀ i, h i i = 0) :
    secondQuantized h *ᵥ fockBasis (Finset.univ : Finset (Fin N)) = 0 := by
  rw [secondQuantized]
  simp only [sum_mulVec, smul_mulVec']
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  by_cases hij : i = j
  · subst j
    rw [fockCreate_annihilate_basis_self]
    simp [hdiag i]
  · rw [fockCreate_annihilate_basis_of_ne (i := j) (j := i) (Ne.symm hij)]
    simp [hij]

/-- `thm-ssh-fock-number-sector`: the second-quantized SSH Hamiltonian
preserves every eigenspace of the total number operator. -/
theorem ssh_fock_preserves_number_sector (v w : ℂ) (k : ℂ)
    (ψ : NModeState 4) (hψ : totalNumber *ᵥ ψ = k • ψ) :
    totalNumber *ᵥ (sshFockHamiltonian v w *ᵥ ψ) =
      k • (sshFockHamiltonian v w *ᵥ ψ) := by
  rw [sshFockHamiltonian]
  exact secondQuantized_preserves_number_sector (sshHamiltonian v w) k ψ hψ

/-- `thm-ssh-fock-vacuum-zero`: the Fock vacuum is an exact zero mode of the
second-quantized SSH Hamiltonian. -/
theorem ssh_fock_vacuum_zero (v w : ℂ) :
    sshFockHamiltonian v w *ᵥ fockVacuumN = 0 := by
  rw [sshFockHamiltonian]
  exact secondQuantized_vacuum (sshHamiltonian v w)

/-- `thm-ssh-fock-full-zero`: the fully occupied Fock state is an exact zero
mode of the second-quantized SSH Hamiltonian. -/
theorem ssh_fock_full_zero (v w : ℂ) :
    sshFockHamiltonian v w *ᵥ
      fockBasis (Finset.univ : Finset (Fin 4)) = 0 := by
  rw [sshFockHamiltonian]
  apply secondQuantized_full
  intro i
  fin_cases i <;> simp [sshHamiltonian, Matrix.of_apply]

/-- `thm-ssh-fock-sector-dimensions`: the `k`-particle sector has dimension
`Nat.choose 4 k`. -/
theorem ssh_fock_sector_dimensions (k : ℕ) :
    Fintype.card {S : Finset (Fin 4) // S.card = k} = Nat.choose 4 k := by
  rw [Fintype.card_finset_len, Fintype.card_fin]

end LoomSciPhys
