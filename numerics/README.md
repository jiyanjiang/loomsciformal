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
