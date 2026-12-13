---
title: Part I — Spins and finite systems
lead: Three small models that make the rest of the book checkable.
kicker: E1 READING EDITION · PART I
---

## Why start here

The first three chapters use the smallest non-trivial Hilbert spaces in the
book. A single spin-1/2 is a two-dimensional complex space. Two spins give four
states. Three spins give eight. Every operator can be written as an explicit
matrix, and every spectrum can be checked by hand or by a short exact
diagonalization.

That is the point. Before adding topology, Fock space, or micromagnetics, we
want a reader to see the full evidence chain on a model that is small enough to
hold in working memory:

```text
definition -> operator -> spectrum -> Lean statement -> numerical check
```

## Reading order

1. **[Spin algebra](/formal/condensed-matter/spin/)** — Pauli matrices,
   commutators, `S^2`, `S_z`, and the two-spin singlet/triplet basis.
2. **[Heisenberg dimer](/formal/condensed-matter/heisenberg-dimer/)** — the
   exchange term `H = J S_1 dot S_2`, the singlet/triplet splitting, and the
   first composition edge.
3. **[Three-spin Heisenberg triangle](/formal/condensed-matter/three-spin-heisenberg/)**
   — a quartet, two doublets, and the first frustrated finite spectrum.

The chapters are not a sequence of definitions to memorize. Each one asks a
question, fixes a model, states what is proved, and shows where a numerical
check enters.

## What you should be able to do

After Part I, you should be able to:

- write the spin-1/2 operators as Pauli matrices and compute their commutators;
- construct the two-spin product basis and the singlet/triplet states;
- derive the dimer energies from `S^2`;
- explain why the symmetric triangle has one quartet and two doublets;
- run a small exact diagonalization and compare it with the analytic spectrum;
- say precisely what `formal_status: proved` and `statement_audit: passed` mean,
  and what they do **not** mean.

## Practice and code

- **[Problem Set 1](/formal/book/problem-set-1/)** — analytic, numerical,
  formal, and source-boundary exercises.
- **[Lab 1](/formal/book/lab-1/)** — exact diagonalization of the dimer and
  triangle with `numerics/spin_finite/ed.py`.

The lab is a teaching lab, not a numerical claim. It prints spectra and helps
you check the algebra; it does not create a run manifest or change a status
axis.

## Where this leads

Part II moves from spins to fermions. The two-spin singlet/triplet basis becomes
the local building block for the Heisenberg dimer, while the Fock-space chapters
introduce the occupation-number language needed for the SSH chain.

## Boundary

This part is finite-dimensional and source-review pending. The Lean statements
are kernel-checked, but the physical interpretation is not a confirmation claim.
A numerical spectrum matching an analytic formula is evidence about the model,
not evidence that the model describes a particular material.
