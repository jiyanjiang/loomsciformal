import LoomSciPhys.SecondQuantizationProperties
import LoomSciPhys.SSHSecondQuantized

/-!
# Many-body structure of the second-quantized SSH chain

The second-quantized SSH Hamiltonian is non-interacting, so its total
occupation number is conserved and, for real hoppings, it is Hermitian.
Both statements are inherited from the generic finite second-quantization
properties.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 1000000
set_option linter.unusedVariables false
set_option linter.unnecessarySimpa false

/-- `thm-ssh-fock-number-conservation`: the total particle number commutes with
the second-quantized SSH Hamiltonian. -/
theorem ssh_fock_number_conservation (v w : ℂ) :
    totalNumber * sshFockHamiltonian v w =
      sshFockHamiltonian v w * totalNumber := by
  rw [sshFockHamiltonian]
  exact secondQuantized_number_conservation (sshHamiltonian v w)

/-- `thm-ssh-fock-hermitian`: for real hoppings, the second-quantized SSH
Hamiltonian is Hermitian on the finite Fock space. -/
theorem ssh_fock_hermitian (v w : ℝ) :
    (sshFockHamiltonian (v : ℂ) (w : ℂ)).IsHermitian := by
  rw [sshFockHamiltonian]
  exact secondQuantized_isHermitian (sshHamiltonian (v : ℂ) (w : ℂ))
    (ssh_hamiltonian_hermitian v w)

end LoomSciPhys
