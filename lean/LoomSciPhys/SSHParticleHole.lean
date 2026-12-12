import LoomSciPhys.SSHChiral

/-!
# Particle-hole conjugation for the second-quantized SSH chain

For real hoppings, the Fock-space SSH Hamiltonian has real matrix entries.
Combining complex conjugation with the many-body chiral involution therefore
gives an antiunitary particle-hole transformation

`C ψ = U · conj ψ`.

It satisfies the finite-dimensional antiunitary relation

`C (H_F ψ) = - H_F (C ψ)`.

This is the particle-hole partner of the unitary chiral symmetry in
`LoomSciPhys/SSHChiral.lean`.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Creation matrices have real entries. -/
lemma fockCreate_real {N : ℕ} (i : Fin N) (S T : Finset (Fin N)) :
    star (fockCreate i S T) = fockCreate i S T := by
  rw [fockCreate]
  simp only [Matrix.of_apply]
  by_cases h : i ∉ T ∧ S = insert i T
  · simp [h, fockSign]
  · simp [h]

/-- Annihilation matrices have real entries. -/
lemma fockAnnihilate_real {N : ℕ} (i : Fin N) (S T : Finset (Fin N)) :
    star (fockAnnihilate i S T) = fockAnnihilate i S T := by
  rw [fockAnnihilate]
  simp only [Matrix.of_apply]
  by_cases h : i ∈ T ∧ S = T.erase i
  · simp [h, fockSign]
  · simp [h]

/-- Fermionic bilinears have real entries. -/
lemma fockBilinear_real {N : ℕ} (i j : Fin N) (S T : Finset (Fin N)) :
    star ((fockCreate i * fockAnnihilate j) S T) =
      (fockCreate i * fockAnnihilate j) S T := by
  rw [Matrix.mul_apply, star_sum]
  apply Finset.sum_congr rfl
  intro x _
  rw [show star (fockCreate i S x * fockAnnihilate j x T) =
      star (fockAnnihilate j x T) * star (fockCreate i S x) from star_mul _ _]
  rw [fockCreate_real, fockAnnihilate_real]
  ring

/-- Second quantization of a real single-particle matrix has real entries. -/
lemma secondQuantized_real {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ)
    (hh : ∀ i j, star (h i j) = h i j) (S T : Finset (Fin N)) :
    star (secondQuantized h S T) = secondQuantized h S T := by
  rw [secondQuantized]
  simp [Matrix.sum_apply, Matrix.smul_apply, fockBilinear_real, hh, map_sum,
    _root_.map_mul]

/-- The single-particle SSH matrix has real entries for real hoppings. -/
lemma sshHamiltonian_real (v w : ℝ) (i j : Fin 4) :
    star (sshHamiltonian (v : ℂ) (w : ℂ) i j) =
      sshHamiltonian (v : ℂ) (w : ℂ) i j := by
  fin_cases i <;> fin_cases j <;>
    simp [sshHamiltonian, Matrix.of_apply]

/-- The second-quantized SSH Hamiltonian has real entries for real hoppings. -/
lemma sshFockHamiltonian_real (v w : ℝ) (S T : Finset (Fin 4)) :
    star (sshFockHamiltonian (v : ℂ) (w : ℂ) S T) =
      sshFockHamiltonian (v : ℂ) (w : ℂ) S T := by
  rw [sshFockHamiltonian]
  exact secondQuantized_real (sshHamiltonian (v : ℂ) (w : ℂ))
    (sshHamiltonian_real v w) S T

/-- Componentwise complex conjugation of a Fock state. -/
def conjState {N : ℕ} (ψ : NModeState N) : NModeState N :=
  fun S => star (ψ S)

/-- A real matrix commutes with componentwise complex conjugation. -/
lemma conjState_mulVec_of_real {N : ℕ}
    (M : Matrix (Finset (Fin N)) (Finset (Fin N)) ℂ)
    (hM : ∀ S T, star (M S T) = M S T) (ψ : NModeState N) :
    conjState (M *ᵥ ψ) = M *ᵥ conjState ψ := by
  ext S
  unfold conjState Matrix.mulVec Matrix.dotProduct
  rw [star_sum]
  apply Finset.sum_congr rfl
  intro T _
  rw [show star (M S T * ψ T) = star (M S T) * star (ψ T) by
    rw [star_mul (M S T) (ψ T)]
    ring]
  rw [hM]

/-- Antiunitary particle-hole conjugation for the four-site SSH chain. -/
def sshParticleHole (ψ : NModeState 4) : NModeState 4 :=
  sshFockChiral *ᵥ conjState ψ

/-- `thm-ssh-fock-particle-hole`: particle-hole conjugation reverses the sign
of the second-quantized SSH Hamiltonian for real hoppings. -/
theorem ssh_fock_particle_hole (v w : ℝ) (ψ : NModeState 4) :
    sshParticleHole (sshFockHamiltonian (v : ℂ) (w : ℂ) *ᵥ ψ) =
      -(sshFockHamiltonian (v : ℂ) (w : ℂ) *ᵥ sshParticleHole ψ) := by
  unfold sshParticleHole
  rw [conjState_mulVec_of_real _ (sshFockHamiltonian_real v w)]
  have hanti : sshFockChiral * sshFockHamiltonian (v : ℂ) (w : ℂ) =
      -(sshFockHamiltonian (v : ℂ) (w : ℂ) * sshFockChiral) := by
    have h := congrArg Neg.neg (ssh_fock_chiral_anticommute (v : ℂ) (w : ℂ))
    simpa using h.symm
  calc
    sshFockChiral *ᵥ (sshFockHamiltonian (v : ℂ) (w : ℂ) *ᵥ conjState ψ)
        = (sshFockChiral * sshFockHamiltonian (v : ℂ) (w : ℂ)) *ᵥ conjState ψ := by
          rw [Matrix.mulVec_mulVec]
    _ = (-(sshFockHamiltonian (v : ℂ) (w : ℂ) * sshFockChiral)) *ᵥ
          conjState ψ := by
          rw [hanti]
    _ = -((sshFockHamiltonian (v : ℂ) (w : ℂ) * sshFockChiral) *ᵥ
          conjState ψ) :=
          Matrix.neg_mulVec (conjState ψ) _
    _ = -(sshFockHamiltonian (v : ℂ) (w : ℂ) *ᵥ
          (sshFockChiral *ᵥ conjState ψ)) := by
          rw [Matrix.mulVec_mulVec]

end LoomSciPhys
