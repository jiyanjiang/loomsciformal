import LoomSciPhys.SecondQuantization
import LoomSciPhys.SSH

/-!
# Second-quantized SSH open chain

The four-site SSH single-particle Hamiltonian is lifted to the finite Fock
space by

`H_F = ∑ i j, H_ij • (c_i† c_j)`.

The main theorem identifies the one-particle sector with the original
single-particle matrix.  At `v = 0`, the single-particle edge zero modes lift
to exact one-particle zero modes of the Fock-space Hamiltonian.

This is still a finite-dimensional statement: no thermodynamic limit, no
interacting terms, and no bulk-boundary correspondence.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- Second-quantized four-site SSH Hamiltonian. -/
def sshFockHamiltonian (v w : ℂ) : Matrix (Finset (Fin 4)) (Finset (Fin 4)) ℂ :=
  secondQuantized (sshHamiltonian v w)

/-- `thm-ssh-fock-one-particle`: on the one-particle sector, the
second-quantized SSH Hamiltonian is the original single-particle SSH matrix. -/
theorem ssh_fock_one_particle (v w : ℂ) (ψ : SSHState) :
    sshFockHamiltonian v w *ᵥ oneParticleState ψ =
      oneParticleState (sshHamiltonian v w *ᵥ ψ) :=
  secondQuantized_oneParticle (sshHamiltonian v w) ψ

/-- `thm-ssh-fock-zero-mode-left`: at `v = 0`, the left edge one-particle state
is an exact zero mode of the second-quantized Hamiltonian. -/
theorem ssh_fock_zero_mode_left (w : ℂ) :
    sshFockHamiltonian 0 w *ᵥ fockBasis ({0} : Finset (Fin 4)) = 0 := by
  have hemb : oneParticleState sshLeftZero = fockBasis ({0} : Finset (Fin 4)) := by
    simpa [sshLeftZero] using oneParticleState_single (0 : Fin 4)
  rw [← hemb]
  rw [sshFockHamiltonian, secondQuantized_oneParticle]
  rw [ssh_zero_mode_left]
  simp [oneParticleState]

/-- `thm-ssh-fock-zero-mode-right`: at `v = 0`, the right edge one-particle
state is an exact zero mode of the second-quantized Hamiltonian. -/
theorem ssh_fock_zero_mode_right (w : ℂ) :
    sshFockHamiltonian 0 w *ᵥ fockBasis ({3} : Finset (Fin 4)) = 0 := by
  have hemb : oneParticleState sshRightZero = fockBasis ({3} : Finset (Fin 4)) := by
    simpa [sshRightZero] using oneParticleState_single (3 : Fin 4)
  rw [← hemb]
  rw [sshFockHamiltonian, secondQuantized_oneParticle]
  rw [ssh_zero_mode_right]
  simp [oneParticleState]

end LoomSciPhys
