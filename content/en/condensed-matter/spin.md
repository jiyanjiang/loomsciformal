---
schema: loomsci.formal.chapter.v1
chapter_id: cm-spin
slug: spin
mechanism_ref: mechanisms/cm-spin.json
lang: en
title: Spin algebra
subtitle: Spin-1/2, Pauli matrices, and the two-spin singlet/triplet
part: 1
part_title: Spin and magnetism
order: 1
reading_minutes: 22
prerequisites: []
translation_status: source
updated_at: 2026-12-09
node_refs: []
---

## What this chapter asks

How can a two-level quantum system carry angular momentum? What are the
operators, commutation relations, and eigenstates of a spin-1/2 object? And
what happens when two spin-1/2 objects are combined?

This chapter builds the smallest non-trivial model in magnetism. It is small
enough to write down with explicit matrices, but rich enough to contain the
singlet/triplet structure that reappears in exchange interactions, the
Heisenberg dimer, and many later models.

The chapter is deliberately finite-dimensional. No thermodynamic limit, field
theory, or topology is assumed.

## Learning objectives

After this chapter, a reader should be able to:

1. write the spin-1/2 operators as Pauli matrices;
2. derive the commutation relations of spin operators;
3. compute the spectrum of `S^2` and `S_z` for one spin-1/2;
4. apply raising and lowering operators to the computational basis;
5. construct the two-spin singlet and triplet states;
6. distinguish an informal proof from a Lean proof.

## Prerequisites

- complex numbers and 2-by-2 matrices;
- vector spaces, bases, eigenvalues, and eigenvectors;
- Dirac notation at the level of `|up>` and `|down>`;
- the idea of a tensor product of two two-dimensional spaces.

No prior knowledge of magnetism is required.

## Physical picture

A spin-1/2 object is not a tiny classical arrow. It is a two-dimensional
quantum system whose observable angular momentum has a fixed magnitude and
two possible values along a chosen axis.

In units where `hbar = 1`, the three spin components are half the Pauli
matrices. The non-commutativity of those matrices is the algebraic origin of
the quantum behaviour: different spin components cannot be sharp at the same
time. The total spin squared, `S^2`, commutes with every component and can be
sharp together with one chosen component, conventionally `S_z`.

For two spins, the tensor product has four states. Those four states split
into one singlet and three triplet states. The singlet is rotationally
invariant and entangled; the triplet carries total spin one. This is the first
example of angular-momentum addition and the first place where an exchange
Hamiltonian becomes natural.

Throughout this chapter we use `hbar = 1`. Restoring `hbar` only requires
multiplying each spin operator by `hbar`.

## Definitions

:::definition
id: def-spin-half-state-space
lean_target: LoomSciPhys/Spin.lean
---
The state space of a single spin-1/2 is a two-dimensional complex Hilbert
space

`H_1 = C^2`

with an orthonormal basis written as

`|up> = (1, 0)^T`, `|down> = (0, 1)^T`.

A general pure state is `alpha |up> + beta |down>` with
`|alpha|^2 + |beta|^2 = 1`. In this basis, `|up>` and `|down>` are the
eigenstates of `S_z` with eigenvalues `+1/2` and `-1/2`.
:::

:::definition
id: def-pauli-matrices
lean_target: LoomSciPhys/Spin.lean
---
The Pauli matrices are

`sigma_x = [[0, 1], [1, 0]]`,

`sigma_y = [[0, -i], [i, 0]]`,

`sigma_z = [[1, 0], [0, -1]]`.

They are Hermitian, traceless, and square to the identity:

`sigma_i^2 = I_2` for `i = x, y, z`.
:::

:::definition
id: def-spin-operators
lean_target: LoomSciPhys/Spin.lean
---
The spin operators are

`S_i = (1/2) sigma_i`, `i = x, y, z`,

and the total spin squared is

`S^2 = S_x^2 + S_y^2 + S_z^2`.

With `hbar = 1`, these operators have the usual angular-momentum dimensions
of action. The commutator of two operators is `[A, B] = A B - B A`.
:::

:::definition
id: def-ladder-operators
lean_target: LoomSciPhys/Spin.lean
---
The raising and lowering operators are

`S_+ = S_x + i S_y`,

`S_- = S_x - i S_y`.

They are not Hermitian: `(S_+)^dagger = S_-`. They are useful because they
move between `S_z` eigenstates.
:::

:::definition
id: def-two-spin-total
lean_target: LoomSciPhys/Spin.lean
---
For two spin-1/2 objects, the two-spin state space is

`H_2 = H_1 tensor H_1`,

with product basis

`|up up>`, `|up down>`, `|down up>`, `|down down>`.

The total spin operator is

`S = S_1 + S_2`,

where `S_1` acts on the first factor and `S_2` on the second. The total spin
squared is

`S^2 = S_x^2 + S_y^2 + S_z^2`.
:::

## Theorems

:::theorem
id: thm-pauli-algebra
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
lean_target: LoomSciPhys/Spin.lean
assumptions:
  - The Pauli matrices are the standard matrices in def-pauli-matrices.
  - Indices i, j, k range over x, y, z.
  - The Levi-Civita symbol is normalized by epsilon_xyz = +1.
dependencies:
  - def-pauli-matrices
source_refs:
  - sakurai-2020
  - nielsen-chuang-2010
---
**Statement.** The Pauli matrices satisfy

`sigma_i sigma_j = delta_ij I_2 + i epsilon_ijk sigma_k`,

with summation over the repeated index `k`.
:::

:::theorem
id: thm-spin-commutation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
lean_target: LoomSciPhys/Spin.lean
assumptions:
  - hbar = 1.
  - S_i = (1/2) sigma_i.
  - The Pauli algebra of thm-pauli-algebra holds.
dependencies:
  - def-spin-operators
  - thm-pauli-algebra
source_refs:
  - sakurai-2020
  - cohen-tannoudji-1977
---
**Statement.** The spin operators satisfy

`[S_i, S_j] = i epsilon_ijk S_k`,

with summation over `k`.
:::

:::theorem
id: thm-casimir-spin-half
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
lean_target: LoomSciPhys/Spin.lean
assumptions:
  - The state space is C^2.
  - S_i = (1/2) sigma_i.
  - S^2 = S_x^2 + S_y^2 + S_z^2.
dependencies:
  - def-spin-operators
  - def-pauli-matrices
source_refs:
  - sakurai-2020
  - griffiths-2018
---
**Statement.** On the spin-1/2 state space,

`S^2 = (3/4) I_2`.

In particular, every vector in `C^2` is an eigenvector of `S^2` with
eigenvalue `3/4`.
:::

:::theorem
id: thm-sz-spectrum
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
lean_target: LoomSciPhys/Spin.lean
assumptions:
  - The basis is |up> = (1, 0)^T and |down> = (0, 1)^T.
  - S_z = (1/2) sigma_z.
dependencies:
  - def-spin-half-state-space
  - def-pauli-matrices
source_refs:
  - sakurai-2020
  - cohen-tannoudji-1977
---
**Statement.** The operator `S_z` has eigenvalues `+1/2` and `-1/2`, with
eigenvectors `|up>` and `|down>` respectively.
:::

:::theorem
id: thm-ladder-spin-half
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
lean_target: LoomSciPhys/Spin.lean
assumptions:
  - S_+ = S_x + i S_y and S_- = S_x - i S_y.
  - The basis is |up>, |down>.
dependencies:
  - def-ladder-operators
  - def-spin-half-state-space
source_refs:
  - sakurai-2020
  - griffiths-2018
---
**Statement.** The ladder operators act as

`S_+ |down> = |up>`, `S_+ |up> = 0`,

`S_- |up> = |down>`, `S_- |down> = 0`.
:::

:::theorem
id: thm-two-spin-singlet-triplet
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
lean_target: LoomSciPhys/Spin.lean
assumptions:
  - Two spin-1/2 objects.
  - S = S_1 + S_2 and S^2 = S_x^2 + S_y^2 + S_z^2.
  - The product basis is |up up>, |up down>, |down up>, |down down>.
dependencies:
  - def-two-spin-total
  - thm-casimir-spin-half
source_refs:
  - sakurai-2020
  - cohen-tannoudji-1977
---
**Statement.** The two-spin space decomposes into one singlet and three
triplet states:

`|1, 1> = |up up>`,

`|1, 0> = (|up down> + |down up>) / sqrt(2)`,

`|1, -1> = |down down>`,

`|0, 0> = (|up down> - |down up>) / sqrt(2)`.

The triplet states have `S^2 = 2`; the singlet has `S^2 = 0`. The
corresponding `S_z` eigenvalues are `+1, 0, -1` for the triplet and `0` for
the singlet.
:::

## Proof sketches

The proofs below are informal. They do not change the formal status of the
theorems, which remains `unstated` until a Lean statement exists.

**Pauli algebra.** Compute the products directly. The diagonal products give
`sigma_x^2 = sigma_y^2 = sigma_z^2 = I_2`. The off-diagonal products give
`sigma_x sigma_y = i sigma_z`, `sigma_y sigma_z = i sigma_x`, and
`sigma_z sigma_x = i sigma_y`; reversing the order changes the sign. These
six identities are exactly the content of the Pauli algebra.

**Spin commutator.** Use `S_i = (1/2) sigma_i` and the Pauli commutator
`[sigma_i, sigma_j] = 2 i epsilon_ijk sigma_k`. Dividing by four gives the
stated spin commutator.

**Casimir for spin-1/2.** Each Pauli matrix squares to the identity, so each
`S_i^2` equals `(1/4) I_2`. Adding the three contributions gives
`S^2 = (3/4) I_2`.

**`S_z` spectrum.** The matrix `S_z = (1/2) diag(1, -1)` is diagonal in the
chosen basis, so its eigenvalues and eigenvectors can be read off directly.

**Ladder action.** In the `|up>, |down>` basis,

`S_+ = [[0, 1], [0, 0]]`, `S_- = [[0, 0], [1, 0]]`.

Multiplying these matrices by the basis vectors gives the four stated
actions.

**Singlet and triplet.** Use

`S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2`.

For two spin-1/2 objects, `S_1^2 = S_2^2 = (3/4) I`, so the first two terms
give `(3/2) I`. The operator `S_1 dot S_2` has eigenvalue `-3/4` on the
singlet and `+1/4` on the triplet. Substitution gives `S^2 = 0` on the
singlet and `S^2 = 2` on the triplet. The stated vectors are the standard
singlet/triplet basis.

## Formalization notes

The Lean target is `LoomSciPhys/Spin.lean`. Mathlib `v4.12.0` is staged and the
file is checked by `lake build`.

Formalized objects:

- `SpinHalf` as `Fin 2 -> Complex`;
- `pauliX`, `pauliY`, `pauliZ` as `Matrix (Fin 2) (Fin 2) Complex`;
- `spinX`, `spinY`, `spinZ` as half the corresponding Pauli matrices;
- `totalSpinSq` as the sum of squares;
- `TwoSpin` as `Fin 4 -> Complex`, with explicit two-spin `S_x`, `S_y`,
  `S_z`, and `S^2` matrices;
- normalized singlet and triplet vectors.

The six theorem statements in this chapter are represented by kernel-checked
Lean theorems: the Pauli algebra, spin commutators, `S^2 = 3/4`,
the `S_z` spectrum, the ladder action, and the two-spin singlet/triplet
spectrum.

The formal status and the physical evidence status are separate. A completed
Lean proof moves `formal_status` to `proved`; it does not by itself establish
any experimental claim.

## Exercises

:::exercise
id: ex-spin-01
difficulty: basic
---
Verify by matrix multiplication that

`sigma_x sigma_y = i sigma_z`, `sigma_y sigma_x = -i sigma_z`.
:::

:::exercise
id: ex-spin-02
difficulty: basic
---
Compute `S^2 |up>` using `S^2 = S_x^2 + S_y^2 + S_z^2`.
:::

:::exercise
id: ex-spin-03
difficulty: basic
---
Compute `S_+ |down>` and `S_- |up>`. Explain why the names raising and
lowering are appropriate.
:::

:::exercise
id: ex-spin-04
difficulty: medium
---
Show that the singlet vector

`|0, 0> = (|up down> - |down up>) / sqrt(2)`

is annihilated by `S_z` and by `S^2`.
:::

:::exercise
id: ex-spin-05
difficulty: medium
---
Compute the eigenvalue of `S_1 dot S_2` on `|1, 1>` and on `|0, 0>`.
:::

## Answers

:::answer
for: ex-spin-01
---
Using the Pauli matrices,

`sigma_x sigma_y = [[i, 0], [0, -i]] = i sigma_z`,

while reversing the order gives `-i sigma_z`. The other Pauli products follow
by cyclic permutation.
:::

:::answer
for: ex-spin-02
---
Each `S_i^2` is `(1/4) I_2`, so

`S^2 |up> = (3/4) |up>`.

The state `|up>` is an eigenvector of `S^2` with eigenvalue `3/4`.
:::

:::answer
for: ex-spin-03
---
`S_+ |down> = |up>` and `S_- |up> = |down>`. In the `S_z` basis, `S_+`
raises the eigenvalue by one unit and `S_-` lowers it by one unit.
:::

:::answer
for: ex-spin-04
---
The singlet is a superposition of `|up down>` and `|down up>` with opposite
signs, so the total `S_z` eigenvalue is `(1/2) + (-1/2) = 0`. Using
`S^2 = (3/2) I + 2 S_1 dot S_2` and `S_1 dot S_2 = -3/4` on the singlet gives
`S^2 = 0`.
:::

:::answer
for: ex-spin-05
---
`S_1 dot S_2` has eigenvalue `+1/4` on the triplet state `|1, 1>` and `-3/4`
on the singlet state `|0, 0>`. Equivalently, `S^2` is `2` on the triplet and
`0` on the singlet.
:::

## Common misconceptions

- **Spin is not a classical arrow.** `|up>` and `|down>` refer to a chosen
  quantization axis, not to a literal spatial orientation.
- **`S^2` is not `S_z^2`.** For spin-1/2, `S^2` has eigenvalue `3/4`, while
  `S_z^2` has eigenvalue `1/4` on both basis states.
- **The singlet is not a product state.** It is entangled; neither spin has a
  definite `S_z` value in the singlet.
- **Units matter.** The matrices above use `hbar = 1`. Restoring `hbar`
  multiplies every spin operator by `hbar`.
- **A formal proof is not a physical confirmation.** Lean can check a
  statement about a model; it cannot by itself confirm that the model describes
  a particular material.

## References

- `sakurai-2020` — J. J. Sakurai and J. Napolitano, *Modern Quantum
  Mechanics*, 3rd ed., Cambridge University Press, 2020, Ch. 3.
- `cohen-tannoudji-1977` — C. Cohen-Tannoudji, B. Diu, and F. Laloë,
  *Quantum Mechanics*, Vol. 1, Wiley, 1977, Ch. IV.
- `nielsen-chuang-2010` — M. A. Nielsen and I. L. Chuang, *Quantum Computation
  and Quantum Information*, 10th anniversary ed., Cambridge University Press,
  2010, Sec. 4.2.
- `griffiths-2018` — D. J. Griffiths and D. F. Schroeter, *Introduction to
  Quantum Mechanics*, 3rd ed., Cambridge University Press, 2018, Ch. 4.

## Related nodes

No material node is linked in this first agent edition. Node links will be
added only after the node audit, so that a formal chapter is not presented as
evidence for a material claim it does not support.
