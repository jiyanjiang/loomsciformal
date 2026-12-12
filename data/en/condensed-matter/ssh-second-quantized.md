---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-second-quantized
slug: ssh-second-quantized
mechanism_ref: mechanisms/cm-ssh-second-quantized.json
lang: en
title: SSH second quantization
subtitle: Lifting the four-site single-particle chain to finite Fock space
part: 3
part_title: Many-body foundations
order: 7
reading_minutes: 15
prerequisites:
  - cm-ssh
  - cm-fock-n
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh
  - cm-fock-n
---

## What this chapter asks

What does it mean to second-quantize the four-site SSH chain? How is the
single-particle hopping matrix lifted to a finite Fock space? And does the
one-particle sector remember the original SSH Hamiltonian exactly?

This chapter answers those questions in the simplest finite setting. It builds
the second-quantized SSH Hamiltonian on the 16-dimensional four-mode Fock space
and proves that its one-particle sector is exactly the four-site SSH matrix.
It then lifts the edge zero modes at `v = 0` to exact Fock-space zero modes.

## Learning objectives

After this chapter, a reader should be able to:

1. write the second-quantized SSH Hamiltonian;
2. explain the one-particle embedding `ψ ↦ ∑ i, ψ_i |{i}>`;
3. state the one-particle-sector equivalence;
4. explain why `c_i† c_j` maps `|{j}>` to `|{i}>`;
5. lift the edge zero modes to the Fock space at `v = 0`.

## Prerequisites

- the four-site SSH Hamiltonian from `cm-ssh`;
- the `N`-mode Fock space and CAR from `cm-fock-n`;
- finite sums and matrix-vector multiplication.

## Physical picture

The single-particle SSH chain has four sites and hoppings `v, w, v`. Its
second quantization replaces each hopping term by a fermionic bilinear:

`|i><j|  ↦  c_i† c_j`.

The resulting Fock-space operator is

`H_F = ∑_{i,j} H_ij c_i† c_j`,

where `H` is the four-by-four single-particle SSH matrix. This is a
non-interacting fermionic operator: it moves one particle at a time and has no
density-density or pairing terms.

The Fock space has four modes, so it has `2^4 = 16` occupation states. The
one-particle sector is the four-dimensional subspace spanned by

`|{0}>, |{1}>, |{2}>, |{3}>`.

The main point is that this subspace is closed under `H_F`, and on it `H_F`
acts exactly like the original SSH matrix `H`.

At `v = 0`, the single-particle edge states `|0>` and `|3>` are zero modes.
Their one-particle Fock images `|{0}>` and `|{3}>` are therefore exact
zero-energy states of `H_F(0,w)`.

This chapter does not compute the full many-body spectrum, prove number
conservation as a separate theorem, or introduce interactions, a
thermodynamic limit, or bulk-boundary correspondence.

## Definitions

:::definition
id: def-ssh-fock-space
lean_target: LoomSciPhys/SecondQuantization.lean
---
The four-mode Fock space is

`F_4 = C^{16}`,

with occupation basis

`|S>`, `S ⊆ {0,1,2,3}`.

The one-particle sector is spanned by the four singleton states
`|{0}>, |{1}>, |{2}>, |{3}>`.
:::

:::definition
id: def-ssh-second-quantized-hamiltonian
lean_target: LoomSciPhys/SSHSecondQuantized.lean
---
Let `H(v,w)` be the four-site SSH matrix. Its second quantization is

`H_F(v,w) = ∑_{i,j} H(v,w)_ij c_i† c_j`,

where `c_i†` and `c_i` are the finite Fock-space creation and annihilation
operators from `cm-fock-n`.

This is a non-interacting fermionic operator. It contains only hopping and
on-site bilinears.
:::

:::definition
id: def-ssh-one-particle-embedding
lean_target: LoomSciPhys/SecondQuantization.lean
---
The one-particle embedding of a vector `ψ ∈ C^4` is

`ι(ψ) = ∑_{i=0}^3 ψ_i |{i}>`.

It maps the single-particle SSH state space into the one-particle sector of
the four-mode Fock space.
:::

## Theorems

:::theorem
id: thm-ssh-fock-one-particle
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSecondQuantized.lean
lean_target: LoomSciPhys/SSHSecondQuantized.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The second-quantized Hamiltonian uses H_F = sum H_ij c_i† c_j.
  - The one-particle embedding is ψ ↦ sum ψ_i |{i}>.
dependencies:
  - def-ssh-fock-space
  - def-ssh-second-quantized-hamiltonian
  - def-ssh-one-particle-embedding
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For every single-particle vector `ψ`,

`H_F(v,w) ι(ψ) = ι(H(v,w) ψ)`.

Thus the one-particle sector of the second-quantized Hamiltonian is exactly
the original four-site SSH Hamiltonian.
:::

:::theorem
id: thm-ssh-fock-zero-mode-left
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSecondQuantized.lean
lean_target: LoomSciPhys/SSHSecondQuantized.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The outer hopping v is zero.
  - The left edge state is site 0.
dependencies:
  - thm-ssh-fock-one-particle
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, the Fock state `|{0}>` is an exact zero mode:

`H_F(0,w) |{0}> = 0`.
:::

:::theorem
id: thm-ssh-fock-zero-mode-right
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSecondQuantized.lean
lean_target: LoomSciPhys/SSHSecondQuantized.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The outer hopping v is zero.
  - The right edge state is site 3.
dependencies:
  - thm-ssh-fock-one-particle
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, the Fock state `|{3}>` is an exact zero mode:

`H_F(0,w) |{3}> = 0`.
:::

## Proof sketches

**One-particle sector.** On the single-particle basis state `|{j}>`, the
operator `c_i† c_j` removes the particle at `j` and creates it at `i`. Hence

`c_i† c_j |{j}> = |{i}>`,

and it vanishes when the input mode is not `j`. Therefore

`H_F |{j}> = ∑_i H_ij |{i}>`.

Linearity in `ψ` gives the stated intertwining relation.

**Zero modes.** At `v = 0`, the single-particle SSH matrix annihilates the
edge vectors `|0>` and `|3>`. Applying the one-particle intertwining relation
to those vectors gives

`H_F(0,w) |{0}> = ι(H(0,w)|0>) = 0`,

and similarly for `|{3}>`.

## Formalization notes

The generic second quantization lives in
`LoomSciPhys/SecondQuantization.lean`. It defines

- `secondQuantized h = ∑ i j, h i j • (c_i† c_j)`;
- `oneParticleState ψ = ∑ i, ψ i • |{i}>`;
- the theorem that `secondQuantized h` restricts to `h` on the one-particle
  sector.

The SSH instance is in `LoomSciPhys/SSHSecondQuantized.lean`. It defines
`sshFockHamiltonian v w` and proves the one-particle-sector theorem and the
two edge zero-mode statements.

The proofs are finite-dimensional and use the CAR representation from
`cm-fock-n`. They do not introduce interactions, a thermodynamic limit, or a
bulk-boundary/winding-number construction.

## Exercises

:::exercise
id: ex-ssh-fock-01
difficulty: basic
---
How many occupation states does the four-mode Fock space have? Which four span
the one-particle sector?
:::

:::exercise
id: ex-ssh-fock-02
difficulty: basic
---
Compute `c_2† c_1 |{1}>` and `c_2† c_1 |{0}>`.
:::

:::exercise
id: ex-ssh-fock-03
difficulty: intermediate
---
Use the one-particle intertwining relation to explain why the edge zero modes
at `v = 0` lift to Fock-space zero modes.
:::

:::exercise
id: ex-ssh-fock-04
difficulty: intermediate
---
Why does `H_F` not mix the one-particle sector with the two-particle sector?
:::

## Answers

:::answer
for: ex-ssh-fock-01
---
There are `2^4 = 16` occupation states. The one-particle sector is spanned by
`|{0}>`, `|{1}>`, `|{2}>`, and `|{3}>`.
:::

:::answer
for: ex-ssh-fock-02
---
`c_2† c_1 |{1}> = |{2}>`. The second expression is zero because mode `1` is
not occupied in `|{0}>`, so `c_1` annihilates it.
:::

:::answer
for: ex-ssh-fock-03
---
If `H(0,w)|0> = 0`, then
`H_F(0,w)|{0}> = ι(H(0,w)|0>) = 0`. The same argument applies to site `3`.
:::

:::answer
for: ex-ssh-fock-04
---
Every term `c_i† c_j` removes one particle and creates one particle, so it
preserves the total occupation number. Starting from a one-particle state, the
result remains one-particle.
:::

## Common misconceptions

- **Second quantization is not a new interaction.** For a single-particle
  matrix `H`, `∑ H_ij c_i† c_j` is still non-interacting.
- **The Fock space is not the four-dimensional single-particle space.** It has
  dimension 16.
- **The one-particle sector is not the whole Fock space.** It is the span of
  the four singleton occupation states.
- **The edge zero mode is a one-particle state.** It is not a many-body
  degeneracy theorem.
- **No thermodynamic limit is taken.** The chain still has four sites.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter combines `cm-ssh` (the four-site single-particle chain) with
`cm-fock-n` (the finite Fock space and CAR). It is the first many-body lift of
the SSH model in this series. The full many-body spectrum, number conservation,
and interactions remain future work.
