import LoomSciPhys.SSHChain
import LoomSciPhys.ChiralSymmetry
import LoomSciPhys.SSHParticleHole

/-!
# Unified many-body chiral and particle-hole symmetry

For the unified even-length SSH chain of `2M+2` sites, define the Fock-space
chiral involution

`U |S> = (∏ i in S, (-1)^i) |S>`.

It satisfies

`U H_F(v,w) U = -H_F(v,w)`,

so it anticommutes with the Fock Hamiltonian and pairs eigenstates with
energies `E` and `-E`.

For real hoppings, complex conjugation commutes with the real Fock matrix.
The composition `C = U · conj` is an antiunitary particle-hole map satisfying
`C(H_F ψ) = -H_F(Cψ)`.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- The alternating sign function for the unified chain. -/
def sshChainGamma (M : ℕ) : Fin (2 * M + 2) → ℂ :=
  fun i => if i.val % 2 = 0 then (1 : ℂ) else (-1 : ℂ)

/-- Each alternating sign squares to one. -/
lemma sshChainGamma_sq (M : ℕ) (i : Fin (2 * M + 2)) :
    sshChainGamma M i * sshChainGamma M i = 1 := by
  unfold sshChainGamma
  by_cases hi : i.val % 2 = 0 <;> simp [hi]

/-- Adjacent bonds change sign under the alternating chiral signs. -/
lemma sshChainGamma_coefficient (M : ℕ) (v w : ℂ)
    (i j : Fin (2 * M + 2)) :
    sshChainGamma M i * sshChainGamma M j *
      sshChainHamiltonian M v w i j =
      -sshChainHamiltonian M v w i j := by
  by_cases h : i.val + 1 = j.val
  · have h' : ¬ j.val + 1 = i.val := by omega
    have hpar : j.val % 2 = (i.val + 1) % 2 := by rw [← h]
    by_cases hi : i.val % 2 = 0
    · have hj : j.val % 2 = 1 := by
        rw [hpar, Nat.succ_mod_two_eq_one_iff]
        exact hi
      simp [sshChainGamma, sshChainHamiltonian, Matrix.of_apply, h, h', hi, hj]
    · have hi1 : i.val % 2 = 1 := by omega
      have hj : j.val % 2 = 0 := by
        rw [hpar, Nat.succ_mod_two_eq_zero_iff]
        exact hi1
      simp [sshChainGamma, sshChainHamiltonian, Matrix.of_apply, h, h', hi1, hj]
  · by_cases h' : j.val + 1 = i.val
    · by_cases hj : j.val % 2 = 0
      · have hi : i.val % 2 = 1 := by
          have hpar : i.val % 2 = (j.val + 1) % 2 := by rw [← h']
          rw [hpar, Nat.succ_mod_two_eq_one_iff]
          exact hj
        simp [sshChainGamma, sshChainHamiltonian, Matrix.of_apply, h, h', hi, hj]
      · have hj1 : j.val % 2 = 1 := by omega
        have hi : i.val % 2 = 0 := by
          have hpar : i.val % 2 = (j.val + 1) % 2 := by rw [← h']
          rw [hpar, Nat.succ_mod_two_eq_zero_iff]
          exact hj1
        simp [sshChainGamma, sshChainHamiltonian, Matrix.of_apply, h, h', hi, hj1]
    · simp [sshChainHamiltonian, Matrix.of_apply, h, h']

/-- The unified Fock-space chiral involution. -/
def sshChainFockChiral (M : ℕ) :
    Matrix (Finset (Fin (2 * M + 2))) (Finset (Fin (2 * M + 2))) ℂ :=
  fockChiral (sshChainGamma M)

/-- `thm-ssh-chain-fock-chiral-square`: the unified Fock chiral operator is an
involution. -/
theorem sshChain_fock_chiral_square (M : ℕ) :
    sshChainFockChiral M * sshChainFockChiral M = 1 := by
  rw [sshChainFockChiral]
  exact fockChiral_square (sshChainGamma M) (sshChainGamma_sq M)

/-- `thm-ssh-chain-fock-chiral-symmetry`: conjugation by the unified chiral
operator reverses the sign of the Fock Hamiltonian. -/
theorem sshChain_fock_chiral_symmetry (M : ℕ) (v w : ℂ) :
    sshChainFockChiral M * sshChainFockHamiltonian M v w *
      sshChainFockChiral M = -sshChainFockHamiltonian M v w := by
  rw [sshChainFockChiral, sshChainFockHamiltonian]
  rw [fockChiral_secondQuantized (sshChainGamma M) (sshChainGamma_sq M)]
  have hcoef : (fun i j =>
      sshChainGamma M i * sshChainGamma M j * sshChainHamiltonian M v w i j) =
      fun i j => -sshChainHamiltonian M v w i j := by
    funext i j
    exact sshChainGamma_coefficient M v w i j
  rw [hcoef]
  change secondQuantized (-sshChainHamiltonian M v w) =
    -secondQuantized (sshChainHamiltonian M v w)
  rw [secondQuantized_neg]

/-- `thm-ssh-chain-fock-chiral-anticommute`: the unified chiral operator
anticommutes with the Fock Hamiltonian. -/
theorem sshChain_fock_chiral_anticommute (M : ℕ) (v w : ℂ) :
    sshChainFockHamiltonian M v w * sshChainFockChiral M =
      -(sshChainFockChiral M * sshChainFockHamiltonian M v w) := by
  have h := congrArg (fun N => sshChainFockChiral M * N)
    (sshChain_fock_chiral_symmetry M v w)
  change sshChainFockChiral M *
      (sshChainFockChiral M * sshChainFockHamiltonian M v w *
        sshChainFockChiral M) =
      sshChainFockChiral M * (-sshChainFockHamiltonian M v w) at h
  have h1 : sshChainFockChiral M *
      (sshChainFockChiral M * sshChainFockHamiltonian M v w *
        sshChainFockChiral M) =
      sshChainFockHamiltonian M v w * sshChainFockChiral M := by
    calc
      sshChainFockChiral M *
          (sshChainFockChiral M * sshChainFockHamiltonian M v w *
            sshChainFockChiral M)
          = (sshChainFockChiral M * sshChainFockChiral M) *
              sshChainFockHamiltonian M v w * sshChainFockChiral M := by
            noncomm_ring
      _ = (1 : Matrix (Finset (Fin (2 * M + 2)))
              (Finset (Fin (2 * M + 2))) ℂ) *
              sshChainFockHamiltonian M v w * sshChainFockChiral M := by
            rw [sshChain_fock_chiral_square M]
      _ = sshChainFockHamiltonian M v w * sshChainFockChiral M := by
            rw [Matrix.one_mul]
  have h2 : sshChainFockChiral M * (-sshChainFockHamiltonian M v w) =
      -(sshChainFockChiral M * sshChainFockHamiltonian M v w) := by
    rw [Matrix.mul_neg]
  rw [h1, h2] at h
  exact h

/-- `thm-ssh-chain-fock-spectrum-symmetric`: eigenstates are paired by the
unified chiral operator with energies `E` and `-E`. -/
theorem sshChain_fock_spectrum_symmetric (M : ℕ) (v w E : ℂ)
    (ψ : NModeState (2 * M + 2))
    (hψ : sshChainFockHamiltonian M v w *ᵥ ψ = E • ψ) :
    sshChainFockHamiltonian M v w *ᵥ (sshChainFockChiral M *ᵥ ψ) =
      (-E) • (sshChainFockChiral M *ᵥ ψ) := by
  calc
    sshChainFockHamiltonian M v w *ᵥ (sshChainFockChiral M *ᵥ ψ)
        = (sshChainFockHamiltonian M v w * sshChainFockChiral M) *ᵥ ψ := by
          rw [Matrix.mulVec_mulVec]
    _ = (-(sshChainFockChiral M * sshChainFockHamiltonian M v w)) *ᵥ ψ := by
          rw [sshChain_fock_chiral_anticommute]
    _ = -((sshChainFockChiral M * sshChainFockHamiltonian M v w) *ᵥ ψ) :=
          Matrix.neg_mulVec ψ _
    _ = -(sshChainFockChiral M *ᵥ (sshChainFockHamiltonian M v w *ᵥ ψ)) := by
          rw [Matrix.mulVec_mulVec]
    _ = -(sshChainFockChiral M *ᵥ (E • ψ)) := by rw [hψ]
    _ = -(E • (sshChainFockChiral M *ᵥ ψ)) := by
          rw [Matrix.mulVec_smul]
    _ = (-E) • (sshChainFockChiral M *ᵥ ψ) := by
          rw [neg_smul]

/-- The unified SSH matrix has real entries for real hoppings. -/
lemma sshChainHamiltonian_real (M : ℕ) (v w : ℝ)
    (i j : Fin (2 * M + 2)) :
    star (sshChainHamiltonian M (v : ℂ) (w : ℂ) i j) =
      sshChainHamiltonian M (v : ℂ) (w : ℂ) i j := by
  by_cases h : i.val + 1 = j.val
  · have h' : ¬ j.val + 1 = i.val := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, h, h', star_if_real]
  · by_cases h' : j.val + 1 = i.val
    · simp [sshChainHamiltonian, Matrix.of_apply, h, h', star_if_real]
    · simp [sshChainHamiltonian, Matrix.of_apply, h, h', star_if_real]

/-- The unified Fock Hamiltonian has real entries for real hoppings. -/
lemma sshChainFockHamiltonian_real (M : ℕ) (v w : ℝ)
    (S T : Finset (Fin (2 * M + 2))) :
    star (sshChainFockHamiltonian M (v : ℂ) (w : ℂ) S T) =
      sshChainFockHamiltonian M (v : ℂ) (w : ℂ) S T := by
  rw [sshChainFockHamiltonian]
  exact secondQuantized_real (sshChainHamiltonian M (v : ℂ) (w : ℂ))
    (sshChainHamiltonian_real M v w) S T

/-- Antiunitary particle-hole conjugation for the unified chain. -/
def sshChainParticleHole (M : ℕ) (ψ : NModeState (2 * M + 2)) :
    NModeState (2 * M + 2) :=
  sshChainFockChiral M *ᵥ conjState ψ

/-- `thm-ssh-chain-fock-particle-hole`: for real hoppings, particle-hole
conjugation reverses the sign of the unified Fock Hamiltonian. -/
theorem sshChain_fock_particle_hole (M : ℕ) (v w : ℝ)
    (ψ : NModeState (2 * M + 2)) :
    sshChainParticleHole M (sshChainFockHamiltonian M (v : ℂ) (w : ℂ) *ᵥ ψ) =
      -(sshChainFockHamiltonian M (v : ℂ) (w : ℂ) *ᵥ
        sshChainParticleHole M ψ) := by
  unfold sshChainParticleHole
  rw [conjState_mulVec_of_real _ (sshChainFockHamiltonian_real M v w)]
  have hanti : sshChainFockChiral M * sshChainFockHamiltonian M (v : ℂ) (w : ℂ) =
      -(sshChainFockHamiltonian M (v : ℂ) (w : ℂ) * sshChainFockChiral M) := by
    have h := congrArg Neg.neg (sshChain_fock_chiral_anticommute M (v : ℂ) (w : ℂ))
    simpa using h.symm
  calc
    sshChainFockChiral M *ᵥ
        (sshChainFockHamiltonian M (v : ℂ) (w : ℂ) *ᵥ conjState ψ)
        = (sshChainFockChiral M * sshChainFockHamiltonian M (v : ℂ) (w : ℂ)) *ᵥ
          conjState ψ := by
          rw [Matrix.mulVec_mulVec]
    _ = (-(sshChainFockHamiltonian M (v : ℂ) (w : ℂ) *
          sshChainFockChiral M)) *ᵥ conjState ψ := by
          rw [hanti]
    _ = -((sshChainFockHamiltonian M (v : ℂ) (w : ℂ) * sshChainFockChiral M) *ᵥ
          conjState ψ) :=
          Matrix.neg_mulVec (conjState ψ) _
    _ = -(sshChainFockHamiltonian M (v : ℂ) (w : ℂ) *ᵥ
          (sshChainFockChiral M *ᵥ conjState ψ)) := by
          rw [Matrix.mulVec_mulVec]

end LoomSciPhys
