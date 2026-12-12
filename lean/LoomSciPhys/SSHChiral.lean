import LoomSciPhys.ChiralSymmetry
import LoomSciPhys.SSHManyBody

/-!
# Many-body chiral symmetry of the SSH chain

The single-particle chiral operator `Γ = diag(1, -1, 1, -1)` is lifted to the
Fock-space involution

`U |S> = (∏ i in S, Γ_ii) |S>`.

It satisfies

`U H_F(v,w) U = -H_F(v,w)`,

and therefore anticommutes with the second-quantized SSH Hamiltonian.  As a
consequence, eigenstates are paired by `U` with energies `E` and `-E`.

This is the finite-dimensional many-body version of the single-particle chiral
symmetry.  It is not a particle-hole antiunitary construction and does not
include interactions or a thermodynamic limit.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- The diagonal sign function extracted from the single-particle chiral
operator. -/
def sshChiralSignFun : Fin 4 → ℂ :=
  fun i => sshChiral i i

/-- Each chiral sign squares to one. -/
lemma sshChiralSignFun_sq (i : Fin 4) :
    sshChiralSignFun i * sshChiralSignFun i = 1 := by
  fin_cases i <;> simp [sshChiralSignFun, sshChiral]

/-- The single-particle SSH matrix changes sign under the diagonal chiral
signs. -/
lemma sshChiral_coefficient (v w : ℂ) (i j : Fin 4) :
    sshChiralSignFun i * sshChiralSignFun j * sshHamiltonian v w i j =
      -sshHamiltonian v w i j := by
  fin_cases i <;> fin_cases j <;>
    simp [sshChiralSignFun, sshChiral, sshHamiltonian, Matrix.of_apply]

/-- Negation commutes with second quantization. -/
lemma secondQuantized_neg {N : ℕ} (h : Matrix (Fin N) (Fin N) ℂ) :
    secondQuantized (-h) = -secondQuantized h := by
  rw [secondQuantized, secondQuantized]
  simp only [Matrix.neg_apply, neg_smul, Finset.sum_neg_distrib]

/-- The Fock-space chiral involution for the four-site SSH chain. -/
def sshFockChiral : Matrix (Finset (Fin 4)) (Finset (Fin 4)) ℂ :=
  fockChiral sshChiralSignFun

/-- `thm-ssh-fock-chiral-square`: the many-body chiral operator is an
involution. -/
theorem ssh_fock_chiral_square : sshFockChiral * sshFockChiral = 1 := by
  rw [sshFockChiral]
  exact fockChiral_square sshChiralSignFun sshChiralSignFun_sq

/-- `thm-ssh-fock-chiral-symmetry`: conjugation by the many-body chiral
operator changes the sign of the second-quantized SSH Hamiltonian. -/
theorem ssh_fock_chiral_symmetry (v w : ℂ) :
    sshFockChiral * sshFockHamiltonian v w * sshFockChiral =
      -sshFockHamiltonian v w := by
  rw [sshFockChiral, sshFockHamiltonian]
  rw [fockChiral_secondQuantized sshChiralSignFun sshChiralSignFun_sq]
  have hcoef : (fun i j =>
      sshChiralSignFun i * sshChiralSignFun j * sshHamiltonian v w i j) =
      fun i j => -sshHamiltonian v w i j := by
    funext i j
    exact sshChiral_coefficient v w i j
  rw [hcoef]
  change secondQuantized (-sshHamiltonian v w) = -secondQuantized (sshHamiltonian v w)
  rw [secondQuantized_neg]

/-- `thm-ssh-fock-chiral-anticommute`: the many-body chiral operator
anticommutes with the second-quantized SSH Hamiltonian. -/
theorem ssh_fock_chiral_anticommute (v w : ℂ) :
    sshFockHamiltonian v w * sshFockChiral =
      -(sshFockChiral * sshFockHamiltonian v w) := by
  have h := congrArg (fun M => sshFockChiral * M) (ssh_fock_chiral_symmetry v w)
  change sshFockChiral *
      (sshFockChiral * sshFockHamiltonian v w * sshFockChiral) =
      sshFockChiral * (-sshFockHamiltonian v w) at h
  have h1 : sshFockChiral *
      (sshFockChiral * sshFockHamiltonian v w * sshFockChiral) =
      sshFockHamiltonian v w * sshFockChiral := by
    rw [Matrix.mul_assoc]
    rw [← Matrix.mul_assoc sshFockChiral sshFockChiral
      (sshFockHamiltonian v w * sshFockChiral)]
    rw [ssh_fock_chiral_square, Matrix.one_mul]
  have h2 : sshFockChiral * (-sshFockHamiltonian v w) =
      -(sshFockChiral * sshFockHamiltonian v w) := by
    rw [Matrix.mul_neg]
  rw [h1, h2] at h
  exact h

/-- `thm-ssh-fock-spectrum-symmetric`: eigenstates are paired by the
many-body chiral operator with energies `E` and `-E`. -/
theorem ssh_fock_spectrum_symmetric (v w E : ℂ)
    (ψ : Finset (Fin 4) → ℂ)
    (hψ : sshFockHamiltonian v w *ᵥ ψ = E • ψ) :
    sshFockHamiltonian v w *ᵥ (sshFockChiral *ᵥ ψ) =
      (-E) • (sshFockChiral *ᵥ ψ) := by
  calc
    sshFockHamiltonian v w *ᵥ (sshFockChiral *ᵥ ψ)
        = (sshFockHamiltonian v w * sshFockChiral) *ᵥ ψ := by
          rw [Matrix.mulVec_mulVec]
    _ = (-(sshFockChiral * sshFockHamiltonian v w)) *ᵥ ψ := by
          rw [ssh_fock_chiral_anticommute]
    _ = -((sshFockChiral * sshFockHamiltonian v w) *ᵥ ψ) :=
          Matrix.neg_mulVec ψ _
    _ = -(sshFockChiral *ᵥ (sshFockHamiltonian v w *ᵥ ψ)) := by
          rw [Matrix.mulVec_mulVec]
    _ = -(sshFockChiral *ᵥ (E • ψ)) := by rw [hψ]
    _ = -(E • (sshFockChiral *ᵥ ψ)) := by
          rw [Matrix.mulVec_smul]
    _ = (-E) • (sshFockChiral *ᵥ ψ) := by
          rw [neg_smul]

end LoomSciPhys
