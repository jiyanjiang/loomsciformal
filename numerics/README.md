# LoomSci numerical layer

This directory contains executable numerical evidence for LoomSci Formal.
It is deliberately separate from the Lean package and from the formal build
dependency graph.

## First slice: finite SSH chain exact diagonalization

Bootstrap a local environment:

```bash
cd numerics
./bootstrap.sh
```

Or manually:

```bash
python3 -m pip install -r numerics/requirements.txt
```

Run from the `numerics` directory:

```bash
cd numerics
python3 -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json
```

The runner writes:

```text
ssh_chain_ed/runs/<run_id>/cases.json
ssh_chain_ed/runs/<run_id>/spectrum.csv
ssh_chain_ed/runs/<run_id>/manifest.json
library/runs/<run_id>.json
```

It computes a deterministic `run_id` from the canonical config and the current
git commit, validates the `v = 0` spectrum against the analytic multiset, checks
the two edge zero modes, and checks the chiral symmetry at sampled nonzero `v`.

Run the numerical tests:

```bash
cd numerics
make test
# or
PYTHONPATH=. .venv/bin/python -m unittest discover -s tests -v
```

The formal verification gate (`scripts/verify.sh`) does not require NumPy; the
numerical tests are a separate CI step.

## Second slice: finite DMRG for the Heisenberg chain

Run:

```bash
cd numerics
make run-dmrg
```

This compares TeNPy finite-system DMRG with dense exact diagonalization for
`N = 6, 8, 10` and checks bond-dimension stability at `N = 10` with
`chi = 16, 32`.

The run manifest records the TeNPy / SciPy / NumPy versions, the code commit,
the truncation error, and the output hashes. The numerical result is evidence,
not a formal proof.


## N3.1: reduced-unit 1D LLG domain wall

Run:

```bash
cd numerics
make run-llg
```

This relaxes a 180-degree wall with exchange and easy-axis anisotropy only and
compares the width and energy per area with the analytic values `Delta = 1`
and `sigma = 4`. Demagnetization, finite temperature, and SI material
parameters are excluded.

## N3.2: SI-unit Co domain-wall paper-table reproduction

Run:

```bash
cd numerics
make run-co
```

This reuses the N3.1 RK4 kernel and applies the SI scales `Delta = sqrt(A/K)`
and `sigma = 4 sqrt(AK)`. It compares six T = 0 K HCP Co Bloch-wall widths
from Table II of Moreno et al. (2016) for three parameter sets and the in-plane
and c-axis exchange stiffnesses. The paper table is reproduced through its
analytic Bloch-wall relation, not through a full atomistic simulation.

## E1 Part I lab: finite spin exact diagonalization

Run:

```bash
cd numerics
make run-spin
```

This is a teaching lab, not a numerical claim. It diagonalizes the two-spin
Heisenberg dimer and the symmetric three-spin triangle, and prints the
singlet/triplet and quartet/doublet spectra used in E1 Part I.


## C1 Part II lab: Fock space and SSH second quantization

Run:

```bash
cd numerics
make run-fock
```

This is a teaching lab, not a numerical claim. It builds the occupation basis,
checks the CAR, and compares the one-particle sector of the SSH Fock
Hamiltonian with the single-particle SSH spectrum.


## C1 Part III lab: SSH symmetry, zero modes, and dimer blocks

Run:

```bash
cd numerics
make run-ssh-lab
```

This is a teaching lab, not a numerical claim. It diagonalizes the six-site
open SSH chain at `v = 0` and `v = 0.25`, checks the chiral residual, counts
single-particle zero modes, checks their edge localization, and prints the
four eigenvalues of the local dimer Fock block.

## R2a: dice-lattice Kitaev magnet magnon Chern numbers

Run:

```bash
cd numerics
make run-dice-magnon
```

This constructs the six-mode bosonic Bogoliubov Hamiltonian from
arXiv:2612.09703v1 Eq. (6)-(7), evaluates the Berry curvature Eq. (10) on
periodic momentum meshes, and integrates the three positive-band Chern
numbers Eq. (11). It also runs a gauge-invariant FHS link-variable
cross-check with metric-normalized overlaps. The bounded target is the ordered
tuple `(2, -3, 1)` at `J=0`, `(K, Gamma, Gamma_prime)/E0 = (0, 0.8570,
-0.5153)`, `hbar = 8`; the run records mesh convergence and band-gap
diagnostics.

## R3a: driven PXP Floquet chiral imbalance

Run:

```bash
cd numerics
make run-pxp-floquet
```

This constructs the `k1=0, I=+1` symmetry sector of the periodic PXP chain
from arXiv:2611.37172v2 at `L=32`, verifies the exact sector dimension
`D=77436` and chiral trace `nu0=342`, propagates the two half-cycle Floquet
unitaries with a Chebyshev expansion, and extracts the smallest positive
quasienergy gap from the chiral block `F=P_-(U+U^dagger)/2 P_-` with a
matrix-free Lanczos solve. The bounded target is the BDI saddle-point gap
`0.008807` and the observed gap `0.008952` at `lambda=1`, `omega_D=0.1`.

## R4a-1: spin-1 Kitaev chain chiral-index zero-mode count

Run:

```bash
cd numerics
make run-spin1-kitaev
```

This implements the exact transfer-matrix chiral-index enumeration from
arXiv:2611.25051 Sec. III A for even periodic spin-1 Kitaev chains. It
enumerates all `2^L` bond-charge sectors for `L=4..16`, checks that the summed
chiral index equals the Jacobsthal number `(2^(L+1)+1)/3`, checks that sector
dimensions sum to `3^L`, and records the `L=8` sector-resolved table. This is
the bounded R4a-1 checkpoint; scar/FSA dynamics is not reproduced.
