## What we computed

We diagonalized the finite open SSH chain for `M = 1, 2, 3, 4` at `v = 0`, and added a sampled nonzero-`v` case at `M = 4`, `v = 0.3`, `w = 1`. The calculation is deliberately small: it is a test of the evidence pipeline, not a production-scale simulation.

## Why it matters

At `v = 0` the chain breaks into `M` isolated dimers plus the two edge sites. The exact single-particle spectrum is therefore known:

```text
{0, 0} ∪ {w}^M ∪ {-w}^M
```

The two zero eigenvalues are the edge modes. A numerical result that misses them, or that produces the wrong dimer multiplicities, is not a harmless plotting error; it means the model or the diagonalization is wrong.

## How to read the figure

The figure plots the sorted eigenvalues for the `v = 0` cases. Each column is one chain length. The points at zero are the edge modes; the symmetric points above and below zero are the dimer modes. The numerical values should coincide with the analytic multiset at every point.

## What was checked

- the Hamiltonian is Hermitian;
- the `v = 0` spectrum matches the analytic multiset;
- exactly two zero modes appear at `v = 0`;
- the zero-mode eigenvectors have edge weight `1`;
- the chiral symmetry residual is zero at the sampled nonzero `v`;
- the sampled gapped case has no zero mode.

## What this does not claim

This is a finite-size, non-interacting calculation. It does not establish a thermodynamic limit, a bulk-boundary correspondence, disorder stability, or any experimental claim. It also does not replace the Lean theorem; it is a numerical check of the same finite model.

## Code and reproduction

The code is under `numerics/ssh_chain_ed/`. The run manifest records the code commit, environment, parameters, validation, and output hashes. The exact command is shown in the page. The numerical artifact contains the code, configuration, run outputs, and this narrative.
