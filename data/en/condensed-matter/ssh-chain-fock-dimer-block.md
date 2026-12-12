---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-fock-dimer-block
slug: ssh-chain-fock-dimer-block
mechanism_ref: mechanisms/cm-ssh-chain-fock-dimer-block.json
lang: en
title: Two-particle dimer zero mode and local Fock block
subtitle: Completing the four-state dimer block at v = 0
part: 3
part_title: Many-body foundations
order: 18
reading_minutes: 13
prerequisites:
  - cm-ssh-chain-fock-dimer
  - cm-ssh-chain-zero-modes
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain-fock-dimer
  - cm-ssh-chain-zero-modes
---

## What this chapter asks

What is the fourth state in the local dimer Fock block? Is the fully occupied
dimer state a zero mode? Does this complete the local eigenvalue list
`0, w, -w, 0`?

This chapter proves that the fully occupied dimer state is an exact zero mode
of the unified chain at `v = 0`.

## Learning objectives

After this chapter, a reader should be able to:

1. write the fully occupied dimer state;
2. explain why it is annihilated by the `w` hopping;
3. state the local Fock block eigenvalues `0, w, -w, 0`;
4. explain how the block fits into the tensor-product structure.

## Prerequisites

- the Fock dimer one-particle states from `cm-ssh-chain-fock-dimer`;
- the exact zero-mode analysis from `cm-ssh-chain-zero-modes`.

## Physical picture

At `v = 0`, each dimer block has four states:

`|0>`, `|2m+1>`, `|2m+2>`, `|2m+1,2m+2>`.

The one-particle symmetric and antisymmetric combinations have energies

`w`, `-w`.

The vacuum has energy `0`. The fully occupied dimer state is also a zero mode:
the hopping tries to move a particle from one dimer site to the other, but the
target site is already occupied, so the process is blocked by Fermi statistics.

Thus the local dimer Fock block has eigenvalues

`0, w, -w, 0`.

This completes the local tensor-product factor. The full many-body spectrum at
`v = 0` is obtained by combining these factors over all dimers and the edge
zero modes.

## Definitions

:::definition
id: def-ssh-chain-fock-dimer-full
lean_target: LoomSciPhys/SSHChainFockDimer.lean
---
The fully occupied dimer state is

`|2m+1, 2m+2>`.

It is the two-particle basis state of the dimer block.
:::

## Theorems

:::theorem
id: thm-ssh-chain-fock-dimer-full-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainFockDimer.lean
lean_target: LoomSciPhys/SSHChainFockDimer.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - m < M.
dependencies:
  - def-ssh-chain-fock-dimer-full
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The fully occupied dimer state is an exact zero mode:

`H_F(0,w) |2m+1,2m+2> = 0`.
:::

## Proof sketches

On the two dimer sites, the only nonzero terms are

`c_{2m+1}† c_{2m+2}` and `c_{2m+2}† c_{2m+1}`.

On the fully occupied state `|2m+1,2m+2>`, the annihilation operator removes one
particle, but the target site is still occupied, so the creation operator is
blocked. Both terms vanish. All other terms have zero coefficient at `v = 0`.

Therefore the state is a zero mode.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainFockDimer.lean`. It proves the full dimer
zero-mode theorem by expanding the second-quantized Hamiltonian and checking
the two possible nonzero hopping terms.

Combined with the earlier one-particle dimer eigenstates, this gives the local
Fock block spectrum

`0, w, -w, 0`.

## Exercises

:::exercise
id: ex-ssh-chain-block-01
difficulty: basic
---
List the four states of one dimer Fock block.
:::

:::exercise
id: ex-ssh-chain-block-02
difficulty: basic
---
Why is the fully occupied dimer state a zero mode?
:::

:::exercise
id: ex-ssh-chain-block-03
difficulty: intermediate
---
What are the eigenvalues of the local dimer Fock block?
:::

:::exercise
id: ex-ssh-chain-block-04
difficulty: intermediate
---
How do the local dimer blocks combine to give the full `v = 0` many-body
spectrum?
:::

## Answers

:::answer
for: ex-ssh-chain-block-01
---
`|0>`, `|2m+1>`, `|2m+2>`, `|2m+1,2m+2>`.
:::

:::answer
for: ex-ssh-chain-block-02
---
The hopping would move one particle to an already occupied site, so both
hopping terms are blocked.
:::

:::answer
for: ex-ssh-chain-block-03
---
`0, w, -w, 0`.
:::

:::answer
for: ex-ssh-chain-block-04
---
Take tensor products of the four-state dimer blocks, multiply by the edge
zero-mode choices, and add the local energies.
:::

## Common misconceptions

- **The full dimer state is not a one-particle state.** It is the two-particle
  state of the dimer block.
- **The local block is not fourfold degenerate.** Its eigenvalues are
  `0, w, -w, 0`.
- **The tensor-product statement is not fully formalized.** This chapter
  proves the missing local zero mode; the global tensor decomposition remains
  future work.
- **No thermodynamic limit is taken.**

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter completes the local dimer Fock block of
`cm-ssh-chain-fock-dimer`. The next step is the global tensor-product
decomposition or an interacting extension.
