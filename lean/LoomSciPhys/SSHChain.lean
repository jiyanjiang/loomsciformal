import LoomSciPhys.SSHSix

/-!
# Unified even-length SSH open chain

For `M : ℕ`, this file defines the open SSH chain with `2M+2` sites and
alternating hoppings

`v, w, v, w, ..., v`.

The chain has chiral operator `diag(1,-1,1,-1,...)`, is Hermitian for real
hoppings, and has two edge zero modes at `v = 0`.

The second-quantized lift is the finite Fock-space operator

`∑ i j, H_ij c_i† c_j`.

The file proves one-particle-sector equivalence, Fock edge zero modes,
particle-number conservation, Fock Hermiticity, and the `k`-particle sector
dimensions.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Real coefficients are fixed by star. -/
lemma star_if_real (p : Prop) [Decidable p] (a b : ℝ) :
    star (if p then (a : ℂ) else (b : ℂ)) =
      if p then (a : ℂ) else (b : ℂ) := by
  split_ifs <;> simp

/-- Unified even-length open SSH Hamiltonian on `2M+2` sites. -/
def sshChainHamiltonian (M : ℕ) (v w : ℂ) :
    Matrix (Fin (2 * M + 2)) (Fin (2 * M + 2)) ℂ :=
  Matrix.of fun i j =>
    if i.val + 1 = j.val then (if i.val % 2 = 0 then v else w)
    else if j.val + 1 = i.val then (if j.val % 2 = 0 then v else w)
    else 0

/-- Unified chiral operator `diag(1,-1,1,-1,...)`. -/
def sshChainChiral (M : ℕ) :
    Matrix (Fin (2 * M + 2)) (Fin (2 * M + 2)) ℂ :=
  Matrix.diagonal fun i => if i.val % 2 = 0 then (1 : ℂ) else (-1 : ℂ)

/-- `thm-ssh-chain-hamiltonian-hermitian`: the unified SSH chain is Hermitian
for real hoppings. -/
theorem sshChain_hamiltonian_hermitian (M : ℕ) (v w : ℝ) :
    (sshChainHamiltonian M (v : ℂ) (w : ℂ)).IsHermitian := by
  rw [Matrix.IsHermitian.ext_iff]
  intro i j
  by_cases h : i.val + 1 = j.val
  · have h' : ¬ j.val + 1 = i.val := by omega
    simp [sshChainHamiltonian, Matrix.of_apply, h, h', star_if_real]
  · by_cases h' : j.val + 1 = i.val
    · simp [sshChainHamiltonian, Matrix.of_apply, h, h', star_if_real]
    · simp [sshChainHamiltonian, Matrix.of_apply, h, h', star_if_real]

/-- `thm-ssh-chain-chiral-symmetry`: conjugation by the alternating sign
operator changes the sign of the chain Hamiltonian. -/
theorem sshChain_chiral_symmetry (M : ℕ) (v w : ℂ) :
    sshChainChiral M * sshChainHamiltonian M v w * sshChainChiral M =
      -sshChainHamiltonian M v w := by
  ext i j
  rw [sshChainChiral, Matrix.mul_diagonal, Matrix.diagonal_mul]
  by_cases h : i.val + 1 = j.val
  · have h' : ¬ j.val + 1 = i.val := by omega
    have hpar : j.val % 2 = (i.val + 1) % 2 := by rw [← h]
    by_cases hi : i.val % 2 = 0
    · have hj : j.val % 2 = 1 := by
        rw [hpar, Nat.succ_mod_two_eq_one_iff]
        exact hi
      simp [sshChainHamiltonian, Matrix.of_apply, h, h', hi, hj]
    · have hi1 : i.val % 2 = 1 := by omega
      have hj : j.val % 2 = 0 := by
        rw [hpar, Nat.succ_mod_two_eq_zero_iff]
        exact hi1
      simp [sshChainHamiltonian, Matrix.of_apply, h, h', hi1, hj]
  · by_cases h' : j.val + 1 = i.val
    · by_cases hj : j.val % 2 = 0
      · have hi : i.val % 2 = 1 := by
          have hpar : i.val % 2 = (j.val + 1) % 2 := by rw [← h']
          rw [hpar, Nat.succ_mod_two_eq_one_iff]
          exact hj
        simp [sshChainHamiltonian, Matrix.of_apply, h, h', hi, hj]
      · have hj1 : j.val % 2 = 1 := by omega
        have hi : i.val % 2 = 0 := by
          have hpar : i.val % 2 = (j.val + 1) % 2 := by rw [← h']
          rw [hpar, Nat.succ_mod_two_eq_zero_iff]
          exact hj1
        simp [sshChainHamiltonian, Matrix.of_apply, h, h', hi, hj1]
    · simp [sshChainHamiltonian, Matrix.of_apply, h, h']

/-- `thm-ssh-chain-zero-modes`: at `v = 0`, the two edge one-particle states
are exact zero modes. -/
theorem sshChain_zero_modes (M : ℕ) (w : ℂ) :
    sshChainHamiltonian M 0 w *ᵥ Pi.single (0 : Fin (2 * M + 2)) 1 = 0 ∧
      sshChainHamiltonian M 0 w *ᵥ
        Pi.single (⟨2 * M + 1, by omega⟩ : Fin (2 * M + 2)) 1 = 0 := by
  constructor
  · rw [Matrix.mulVec_single]
    ext i
    by_cases hi : i.val = 1
    · simp [sshChainHamiltonian, Matrix.of_apply, hi]
    · simp [sshChainHamiltonian, Matrix.of_apply, hi]
  · rw [Matrix.mulVec_single]
    ext i
    by_cases hi : i.val = 2 * M
    · simp [sshChainHamiltonian, Matrix.of_apply, hi]
    · simp [sshChainHamiltonian, Matrix.of_apply, hi]
      omega

/-- Unified second-quantized SSH chain on `2M+2` modes. -/
def sshChainFockHamiltonian (M : ℕ) (v w : ℂ) :
    Matrix (Finset (Fin (2 * M + 2))) (Finset (Fin (2 * M + 2))) ℂ :=
  secondQuantized (sshChainHamiltonian M v w)

/-- `thm-ssh-chain-fock-one-particle`: the one-particle sector is the unified
single-particle chain. -/
theorem sshChain_fock_one_particle (M : ℕ) (v w : ℂ)
    (ψ : Fin (2 * M + 2) → ℂ) :
    sshChainFockHamiltonian M v w *ᵥ oneParticleState ψ =
      oneParticleState (sshChainHamiltonian M v w *ᵥ ψ) :=
  secondQuantized_oneParticle (sshChainHamiltonian M v w) ψ

/-- `thm-ssh-chain-fock-zero-modes`: at `v = 0`, the two edge one-particle
Fock states are exact zero modes. -/
theorem sshChain_fock_zero_modes (M : ℕ) (w : ℂ) :
    sshChainFockHamiltonian M 0 w *ᵥ
        fockBasis ({0} : Finset (Fin (2 * M + 2))) = 0 ∧
      sshChainFockHamiltonian M 0 w *ᵥ
        fockBasis ({⟨2 * M + 1, by omega⟩} : Finset (Fin (2 * M + 2))) = 0 := by
  constructor
  · rw [← oneParticleState_single (0 : Fin (2 * M + 2))]
    rw [sshChainFockHamiltonian, secondQuantized_oneParticle]
    rw [(sshChain_zero_modes M w).1]
    simp [oneParticleState]
  · rw [← oneParticleState_single (⟨2 * M + 1, by omega⟩ : Fin (2 * M + 2))]
    rw [sshChainFockHamiltonian, secondQuantized_oneParticle]
    rw [(sshChain_zero_modes M w).2]
    simp [oneParticleState]

/-- `thm-ssh-chain-fock-number-conservation`: the total number operator
commutes with the unified chain Fock Hamiltonian. -/
theorem sshChain_fock_number_conservation (M : ℕ) (v w : ℂ) :
    totalNumber * sshChainFockHamiltonian M v w =
      sshChainFockHamiltonian M v w * totalNumber := by
  rw [sshChainFockHamiltonian]
  exact secondQuantized_number_conservation (sshChainHamiltonian M v w)

/-- `thm-ssh-chain-fock-hermitian`: the unified chain Fock Hamiltonian is
Hermitian for real hoppings. -/
theorem sshChain_fock_hermitian (M : ℕ) (v w : ℝ) :
    (sshChainFockHamiltonian M (v : ℂ) (w : ℂ)).IsHermitian := by
  rw [sshChainFockHamiltonian]
  exact secondQuantized_isHermitian (sshChainHamiltonian M (v : ℂ) (w : ℂ))
    (sshChain_hamiltonian_hermitian M v w)

/-- `thm-ssh-chain-fock-sector-dimensions`: the `k`-particle sector of the
`2M+2`-mode chain has dimension `Nat.choose (2M+2) k`. -/
theorem sshChain_fock_sector_dimensions (M k : ℕ) :
    Fintype.card {S : Finset (Fin (2 * M + 2)) // S.card = k} =
      Nat.choose (2 * M + 2) k := by
  rw [Fintype.card_finset_len, Fintype.card_fin]

end LoomSciPhys
