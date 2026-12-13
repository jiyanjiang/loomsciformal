## What we computed

We computed the ground-state energy of the open spin-1/2 Heisenberg chain with isotropic nearest-neighbor exchange `J = 1`, using finite-system DMRG for `N = 6, 8, 10`. For `N = 10` we ran two bond dimensions, `chi = 16` and `32`, to check stability.

## Why it matters

The Heisenberg chain is the canonical interacting quantum magnet. A DMRG result is only useful if it can be checked against an independent method. For these small systems, dense exact diagonalization is available, so the pilot can compare DMRG and ED directly.

## How to read the figure

The left panel compares DMRG and exact energies as a function of `N`. The right panel shows the absolute energy error at `N = 10` as the bond dimension increases. The error should drop as `chi` grows; if it does not, the DMRG settings or the model are suspect.

## What was checked

- DMRG energy against dense exact diagonalization;
- the variational lower bound;
- truncation error;
- bond-dimension stability at `N = 10`;
- the run environment and output hashes.

## What this does not claim

This is a finite-size benchmark, not a thermodynamic-limit result. It does not establish a phase, a central charge, or a continuum limit. The DMRG agreement is numerical evidence, not a Lean proof and not a source-reviewed reproduction of a paper figure.

## Code and reproduction

The code is under `numerics/heisenberg_dmrg/`. The run manifest records the TeNPy, SciPy, and NumPy versions, the code commit, the truncation error, and the output hashes. The exact command is shown in the page.
