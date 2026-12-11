# Statement audit — 2026-12-11

Scope: formal-statement mapping for `cm-three-spin-heisenberg`.

This is a finite-dimensional statement-mapping audit, not a literature source
review.

## cm-three-spin-heisenberg

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-three-spin-hamiltonian-hermitian` | real `J` gives a Hermitian symmetric-triangle Hamiltonian | `LoomSciPhys.threeSpin_hamiltonian_hermitian` | passed |
| `thm-three-spin-quartet-energy` | every quartet state has energy `3J/4` | `LoomSciPhys.threeSpin_quartet_energy` | passed |
| `thm-three-spin-doublet-energy` | every doublet state has energy `-3J/4` | `LoomSciPhys.threeSpin_doublet_energy` | passed |
| `thm-three-spin-gap` | quartet-doublet gap is `3J/2` | `LoomSciPhys.threeSpin_energy_gap` | passed |
| `thm-three-spin-antiferromagnetic` | for `J > 0`, the doublet is lower | `LoomSciPhys.threeSpin_antiferromagnetic` | passed |

## Boundary

- The matrix model uses explicit unnormalized eigenvectors.
- The exchange constant is complex in eigenvalue statements; Hermiticity and
  the `J > 0` comparison are stated separately.
- Source review remains `pending`.
- `proved` does not imply `confirmed`.
