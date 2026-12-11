---
schema: loomsci.formal.chapter.v1
chapter_id: cm-three-spin-heisenberg
slug: three-spin-heisenberg
mechanism_ref: mechanisms/cm-three-spin-heisenberg.json
lang: en
title: Three-spin Heisenberg triangle
subtitle: Symmetric triangle, quartet/doublet spectrum, and antiferromagnetic preference
part: 1
part_title: Spin and magnetism
order: 3
reading_minutes: 14
prerequisites:
  - cm-spin
  - cm-heisenberg-dimer
translation_status: source
updated_at: 2026-12-11
node_refs: []
---

## What this chapter asks

What happens when three spin-1/2 objects are coupled pairwise on a triangle?
Why does the eight-dimensional product space split into a four-dimensional
quartet and two doublets? And which sector is lower for an antiferromagnetic
coupling?

This chapter extends the dimer composition edge to a three-body interaction
graph. It keeps the same finite-dimensional matrix language.

## Learning objectives

After this chapter, a reader should be able to:

1. write the symmetric three-spin Heisenberg Hamiltonian;
2. identify the quartet and doublet sectors;
3. state the quartet and doublet energies;
4. compute the quartet-doublet gap;
5. explain why the doublet is lower for `J > 0`.

## Prerequisites

- the spin-1/2 operators and two-spin basis from `cm-spin`;
- the dimer Hamiltonian and singlet/triplet spectrum from `cm-heisenberg-dimer`;
- finite-dimensional matrix notation;
- `hbar = 1`.

## Physical picture

Three localized spin-1/2 moments on a triangle are coupled by isotropic exchange.
The total spin is still a good quantum number because every pairwise coupling
has the same strength in the symmetric triangle.

The product space has dimension eight. Angular-momentum addition gives one
quartet with total spin `3/2` and two doublets with total spin `1/2`. In the
symmetric triangle the Hamiltonian is diagonal in this total-spin basis: the
quartet has energy `3J/4`, and both doublets have energy `-3J/4`.

For `J > 0` the doublet is lower. The model is deliberately minimal: it excludes
anisotropy, a magnetic field, disorder, and coupling to an environment.

## Definitions

:::definition
id: def-three-spin-state-space
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
---
The three-spin product space is

`H_3 = C^2 tensor C^2 tensor C^2`,

with ordered product basis

`|up up up>`, `|up up down>`, `|up down up>`, `|up down down>`,
`|down up up>`, `|down up down>`, `|down down up>`, `|down down down>`.

It is an eight-dimensional complex vector space. We use `hbar = 1`.
:::

:::definition
id: def-symmetric-triangle-hamiltonian
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
---
The symmetric three-spin Heisenberg Hamiltonian is

`H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)`,

where `S_A`, `S_B`, and `S_C` are the spin operators on the three sites.
The coupling `J` is the same on every edge of the triangle.

Equivalently, in the total-spin basis,

`H = (J/2) (S_total^2 - (9/4) I)`.
:::

:::definition
id: def-three-spin-total-spin-basis
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
---
The eight product states decompose into:

- one quartet with total spin `3/2` and four states;
- two doublets with total spin `1/2`, four states total.

The explicit vectors used in the formalization are unnormalized eigenvectors.
Their normalization does not affect the eigenvalue equations.
:::

## Theorems

:::theorem
id: thm-three-spin-hamiltonian-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/ThreeSpinHeisenberg.lean
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
assumptions:
  - The state space is the eight-dimensional three-spin product space.
  - The coupling J is real.
  - The Hamiltonian is the symmetric triangle H = J sum of pairwise spin dot products.
dependencies:
  - def-three-spin-state-space
  - def-symmetric-triangle-hamiltonian
source_refs:
  - auerbach-1994
  - sakurai-2020
---
**Statement.** For real `J`, the symmetric three-spin Heisenberg Hamiltonian
is Hermitian.
:::

:::theorem
id: thm-three-spin-quartet-energy
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/ThreeSpinHeisenberg.lean
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
assumptions:
  - The state space is the eight-dimensional three-spin product space.
  - The Hamiltonian is the symmetric triangle.
  - The quartet vectors span the total-spin 3/2 sector.
dependencies:
  - def-three-spin-state-space
  - def-symmetric-triangle-hamiltonian
  - def-three-spin-total-spin-basis
source_refs:
  - auerbach-1994
  - sakurai-2020
---
**Statement.** Every quartet state is an eigenstate of
`H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)` with eigenvalue `3J/4`.
:::

:::theorem
id: thm-three-spin-doublet-energy
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/ThreeSpinHeisenberg.lean
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
assumptions:
  - The state space is the eight-dimensional three-spin product space.
  - The Hamiltonian is the symmetric triangle.
  - The doublet vectors span the two total-spin 1/2 sectors.
dependencies:
  - def-three-spin-state-space
  - def-symmetric-triangle-hamiltonian
  - def-three-spin-total-spin-basis
source_refs:
  - auerbach-1994
  - sakurai-2020
---
**Statement.** Every doublet state is an eigenstate of
`H = J (S_A dot S_B + S_B dot S_C + S_A dot S_C)` with eigenvalue `-3J/4`.
:::

:::theorem
id: thm-three-spin-gap
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/ThreeSpinHeisenberg.lean
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
assumptions:
  - Quartet energy is 3J/4.
  - Doublet energy is -3J/4.
dependencies:
  - thm-three-spin-quartet-energy
  - thm-three-spin-doublet-energy
source_refs:
  - auerbach-1994
---
**Statement.** The quartet-doublet energy gap is `3J/2`.
:::

:::theorem
id: thm-three-spin-antiferromagnetic
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/ThreeSpinHeisenberg.lean
lean_target: LoomSciPhys/ThreeSpinHeisenberg.lean
assumptions:
  - J is a positive real number.
  - The doublet energy is -3J/4 and the quartet energy is 3J/4.
dependencies:
  - thm-three-spin-gap
source_refs:
  - auerbach-1994
---
**Statement.** For `J > 0`, the doublet energy `-3J/4` is lower than the
quartet energy `3J/4`.
:::

## Proof sketches

**Total-spin decomposition.** For three spin-1/2 objects,

`S_total^2 = S_A^2 + S_B^2 + S_C^2 + 2 (S_A dot S_B + S_B dot S_C + S_A dot S_C)`.

Each single-spin Casimir is `3/4 I`, so the first three terms give `9/4 I`.
Therefore the pairwise sum is `(S_total^2 - 9/4 I)/2`. Multiplying by `J`
gives the Hamiltonian in the total-spin basis.

**Spectrum.** The total-spin sectors satisfy `S_total^2 = 15/4 I` on the
quartet and `S_total^2 = 3/4 I` on each doublet. Substitution gives
`3J/4` and `-3J/4`.

**Gap.** Subtract the doublet energy from the quartet energy:

`3J/4 - (-3J/4) = 3J/2`.

**Antiferromagnetic preference.** For `J > 0`, `-3J/4 < 3J/4`, so the doublet
is lower.

## Formalization notes

The Lean target is `LoomSciPhys/ThreeSpinHeisenberg.lean`. The file defines the
eight-dimensional product basis, the symmetric triangle Hamiltonian, explicit
quartet/doublet vectors, and kernel-checked eigenvalue equations.

The formal exchange constant is complex in the matrix eigenvalue statements.
The real-coupling Hermiticity theorem and the `J > 0` comparison are stated
separately. This separates matrix algebra from the physical sign convention.

## Exercises

:::exercise
id: ex-three-spin-01
difficulty: basic
---
Use angular-momentum addition to explain why three spin-1/2 objects give one
quartet and two doublets.
:::

:::exercise
id: ex-three-spin-02
difficulty: basic
---
Compute `S_total^2` on the quartet and on a doublet.
:::

:::exercise
id: ex-three-spin-03
difficulty: intermediate
---
For which sign of `J` is the doublet the lower sector? What happens for the
opposite sign?
:::

## Answers

:::answer
for: ex-three-spin-01
---
Combine two spins first: `1/2 tensor 1/2 = 1 + 0`. Adding the third spin gives
`(1 tensor 1/2) = 3/2 + 1/2` and `(0 tensor 1/2) = 1/2`. Thus one quartet and
two doublets.
:::

:::answer
for: ex-three-spin-02
---
The quartet has `S_total^2 = (3/2)(5/2) = 15/4`. Each doublet has
`S_total^2 = (1/2)(3/2) = 3/4`.
:::

:::answer
for: ex-three-spin-03
---
For `J > 0`, the doublet energy `-3J/4` is lower. For `J < 0`, the quartet
energy `3J/4` is lower.
:::

## Common misconceptions

- **Three spins do not give a single total-spin sector.** The product space
  splits into one quartet and two doublets.
- **The gap is not `J`.** In the symmetric triangle the quartet-doublet gap is
  `3J/2`, not the dimer gap `J`.
- **The vectors in Lean are unnormalized.** Normalization changes the vector,
  not the eigenvalue.
- **A formal proof is not an experimental confirmation.** It verifies the
  matrix model, not a material.

## References

- `auerbach-1994` — A. Auerbach, *Interacting Electrons and Quantum Magnetism*,
  Springer, 1994, Ch. 2.
- `sakurai-2020` — J. J. Sakurai and J. Napolitano, *Modern Quantum Mechanics*,
  3rd ed., Cambridge University Press, 2020, Ch. 3.

## Related nodes

This chapter extends the spin and dimer chapters from two-body exchange to a
three-body triangle. It is the first multi-edge interaction graph in the
formal library.
