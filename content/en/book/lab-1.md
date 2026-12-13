---
title: Lab 1 — Exact diagonalization of the dimer and triangle
lead: A short code path from spin matrices to the Part I spectra.
kicker: E1 READING EDITION · LAB 1
---

## Goal

Build the Heisenberg dimer and the symmetric three-spin triangle as explicit
matrices, diagonalize them, and compare the eigenvalues with the analytic
results from the chapters.

This is a **teaching lab**, not a numerical claim. It does not write a run
manifest or change `numerical_status`.

## Model

For `N` spin-1/2 sites, the Hilbert-space dimension is `2^N`.

Dimer:

```text
H = J S_1 dot S_2
```

Symmetric triangle:

```text
H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)
```

We use `hbar = 1` and `J = 1` unless stated otherwise.

## Run

From the repository root:

```bash
cd numerics
make run-spin
```

The code is in `numerics/spin_finite/ed.py`. It reuses the spin-operator
embedding from the DMRG package and adds the triangle edges.

Key functions:

```python
from spin_finite.ed import dimer_spectrum, triangle_spectrum

print(dimer_spectrum())
print(triangle_spectrum())
```

## Expected output

For `J = 1`:

```text
Dimer:
  -0.750000000000
   0.250000000000
   0.250000000000
   0.250000000000
singlet-triplet gap: 1.000000000000

Triangle:
  -0.750000000000
  -0.750000000000
  -0.750000000000
  -0.750000000000
   0.750000000000
   0.750000000000
   0.750000000000
   0.750000000000
quartet-doublet gap: 1.500000000000
```

## Tasks

1. Confirm that the dimer has one singlet and one threefold triplet.
2. Confirm that the triangle has one quartet and two doublets.
3. Change `J` to `-1`. Which energies change sign? Which degeneracies remain?
4. Add a small magnetic field term `-h (S_1z + S_2z)` to the dimer and describe
   qualitatively how the spectrum changes.
5. Explain why this code is a teaching check rather than a numerical claim.

## What this lab does not claim

- It does not reproduce a paper table.
- It does not include anisotropy, disorder, or a bath.
- It does not establish a thermodynamic-limit result.
- It does not change `formal_status`, `source_review_status`, or
  `evidence_status`.

For a run with a manifest, see the [numerical companion](/formal/numerics/).
