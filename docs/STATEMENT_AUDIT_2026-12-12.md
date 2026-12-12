# Statement audit — 2026-12-12

Scope: formal-statement mapping for `cm-ssh`, the four-site open SSH chain.

This is a finite single-particle matrix audit, not a bulk-boundary
correspondence or a literature source review.

## cm-ssh

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-hamiltonian-hermitian` | real hoppings give a Hermitian four-site SSH matrix | `LoomSciPhys.ssh_hamiltonian_hermitian` | passed |
| `thm-ssh-chiral-symmetry` | `Gamma H Gamma = -H` | `LoomSciPhys.ssh_chiral_symmetry` | passed |
| `thm-ssh-spectrum-symmetric` | eigenpairs pair as `E -> -E` | `LoomSciPhys.ssh_spectrum_symmetric` | passed |
| `thm-ssh-zero-modes` | at `v = 0`, edges 0 and 3 are zero modes | `LoomSciPhys.ssh_zero_mode_left`, `LoomSciPhys.ssh_zero_mode_right` | passed |
| `thm-ssh-no-zero-modes` | for `v != 0`, the kernel is trivial | `LoomSciPhys.ssh_no_zero_mode` | passed |

## Boundary

- The chain has four sites and open boundary conditions.
- There is no Fock space, CAR, winding number, or thermodynamic limit.
- `v = 0` is the zero-mode limit for this chosen open chain; `w = 0` is not.
- Source review remains `pending`.
