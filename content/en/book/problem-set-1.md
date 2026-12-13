---
title: Problem Set 1 — Spins, dimers, and a triangle
lead: Five problems that move from algebra to spectrum to evidence boundaries.
kicker: E1 READING EDITION · PROBLEM SET 1
---

## Instructions

Work the problems in order. Problems 1–3 are pencil-and-paper. Problem 4 uses
the teaching lab. Problem 5 asks you to read a formal status page rather than
compute a number.

You may use the chapter pages:

- [Spin algebra](/formal/condensed-matter/spin/)
- [Heisenberg dimer](/formal/condensed-matter/heisenberg-dimer/)
- [Three-spin Heisenberg triangle](/formal/condensed-matter/three-spin-heisenberg/)

## Problem 1 — Check: Pauli algebra

Using

```text
sigma_x = [[0, 1], [1, 0]]
sigma_y = [[0, -i], [i, 0]]
sigma_z = [[1, 0], [0, -1]]
```

compute:

1. `sigma_x sigma_y` and `sigma_y sigma_x`;
2. the commutator `[S_x, S_y]` with `S_i = sigma_i / 2`;
3. `S^2 = S_x^2 + S_y^2 + S_z^2` on one spin-1/2.

Explain in one sentence why the commutator is the algebraic origin of the
uncertainty relation between two spin components.

## Problem 2 — Derive: the dimer spectrum

For

```text
H = J S_1 dot S_2
```

use

```text
S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2
```

and `S_1^2 = S_2^2 = 3/4` to derive:

1. `E_s = -3J/4` on the singlet;
2. `E_t = +J/4` on each triplet;
3. the singlet-triplet gap `J`;
4. the degeneracy of the triplet.

For which sign of `J` is the singlet the ground state?

## Problem 3 — Derive: the symmetric triangle

For the symmetric triangle

```text
H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)
```

show that

```text
H = (J/2) (S_total^2 - 9/4 I).
```

Use the quartet (`S_total = 3/2`) and doublet (`S_total = 1/2`) sectors to
derive:

1. the quartet energy `3J/4`;
2. the doublet energy `-3J/4`;
3. the quartet-doublet gap `3J/2`;
4. the degeneracies of both sectors.

Why is the doublet lower for `J > 0`?

## Problem 4 — Compute: reproduce the spectra

Run the teaching lab:

```bash
cd numerics
make run-spin
```

1. Record the dimer eigenvalues and the singlet-triplet gap.
2. Record the triangle eigenvalues and the quartet-doublet gap.
3. Compare with Problems 2 and 3.
4. Change `J` to `-1` in a short Python session and explain what changes and
   what does not.
5. Explain why the lab is not a numerical claim in the evidence layer.

## Problem 5 — Read: what does `proved` mean?

Open the [formal status page](/formal/status/) and inspect one theorem from
Part I, for example a dimer theorem.

Answer:

1. What does `formal_status: proved` mean?
2. What does `statement_audit: passed` mean?
3. Why is `source_review_status` still `pending`?
4. What would `evidence_status: confirmed` require that the current page does
   not have?
5. Is a numerical spectrum matching an analytic formula a Lean proof, a
   physical confirmation, or neither?

## Hints

- For Problem 2, act with `S^2` on the singlet and triplet states, or use the
  eigenvalue `S(S+1)`.
- For Problem 3, `S_total^2` has eigenvalues `S(S+1)` with `S = 3/2` or `1/2`.
- For Problem 4, the code uses `J = 1` by default; the eigenvalues scale
  linearly with `J`.
- For Problem 5, read the status semantics on the reference page before
  answering.

## What this problem set does not prove

These exercises check finite-dimensional algebra and a teaching code. They do
not establish a thermodynamic limit, a material parameter, or an experimental
claim. They also do not change any source-review status.
