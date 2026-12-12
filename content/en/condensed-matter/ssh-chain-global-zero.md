---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-global-zero
slug: ssh-chain-global-zero
mechanism_ref: mechanisms/cm-ssh-chain-global-zero.json
lang: en
title: Global tensor-product zero modes
subtitle: Dimer-closed occupation states and zero-energy additivity
part: 3
part_title: Many-body foundations
order: 19
reading_minutes: 15
prerequisites:
  - cm-ssh-chain-fock-dimer-block
  - cm-ssh-chain-zero-modes
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain-fock-dimer-block
  - cm-ssh-chain-zero-modes
---

## What this chapter asks

Which global Fock states are zero modes at `v = 0`? Can we choose each dimer
independently to be empty or fully occupied, while the edge occupations are
arbitrary? Does this give a global tensor-product zero-energy sector?

This chapter proves that every **dimer-closed** occupation state is annihilated
by the unified Fock Hamiltonian at `v = 0`.

## Learning objectives

After this chapter, a reader should be able to:

1. define a dimer-closed occupation set;
2. explain why each dimer may be independently empty or full;
3. state the global zero-mode theorem;
4. count the resulting zero-mode family `2^(M+2)`;
5. explain the zero-energy additivity `0 + ... + 0 = 0`.

## Prerequisites

- the two-particle dimer zero mode from `cm-ssh-chain-fock-dimer-block`;
- the exact zero-mode analysis from `cm-ssh-chain-zero-modes`.

## Physical picture

At `v = 0`, each dimer `(2m+1, 2m+2)` has a two-dimensional local zero-energy
subspace:

`|0>`, `|2m+1,2m+2>`.

The edge sites `0` and `2M+1` are also zero modes and can be occupied freely.

Choosing each dimer independently empty or full, and choosing the two edge
occupations freely, gives

`2^M · 2^2 = 2^(M+2)`

global zero modes. Every such state is a tensor product of local zero modes, so
the energy is the sum of local zeros:

`0 + ... + 0 = 0`.

This chapter formalizes the global zero-mode family. It does not formalize the
full tensor-product decomposition of the `±w` sectors; that remains future
work.

## Definitions

:::definition
id: def-ssh-chain-dimer-closed
lean_target: LoomSciPhys/SSHChainGlobalZero.lean
---
An occupation set `S` is **dimer-closed** when, for every `m < M`, the two
dimer sites `2m+1` and `2m+2` are either both in `S` or both outside `S`.
Edge sites are unconstrained.
:::

:::definition
id: def-ssh-chain-global-zero-family
lean_target: LoomSciPhys/SSHChainGlobalZero.lean
---
The global zero-mode family consists of all Fock basis states `|S>` with `S`
dimer-closed.

It has `2^M` dimer choices and `4` edge choices, hence `2^(M+2)` states.
:::

## Theorems

:::theorem
id: thm-ssh-chain-fock-dimer-closed-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainGlobalZero.lean
lean_target: LoomSciPhys/SSHChainGlobalZero.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - S is dimer-closed.
dependencies:
  - def-ssh-chain-dimer-closed
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** Every dimer-closed occupation basis state is a zero mode:

`S dimer-closed  →  H_F(0,w) |S> = 0`.
:::

## Proof sketches

At `v = 0`, every nonzero hopping connects the two sites of one dimer. Apply
`H_F` to `|S>` term by term.

- If the annihilated site is not in `S`, the term vanishes.
- If the annihilated site is in `S`, dimer-closure implies its partner is also
  in `S`; creation into the partner is blocked by Fermi statistics.
- Edge terms have zero hopping coefficient.

Therefore every term vanishes, so `H_F(0,w)|S> = 0`.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainGlobalZero.lean`. It defines the
dimer-closed predicate and proves the global zero-mode theorem.

The proof uses a support lemma: at `v = 0`, a nonzero matrix element of the
single-particle Hamiltonian can only occur between the two sites of a dimer.

## Exercises

:::exercise
id: ex-ssh-chain-global-01
difficulty: basic
---
How many dimer-closed occupation states are there for `M = 3`?
:::

:::exercise
id: ex-ssh-chain-global-02
difficulty: basic
---
Why can each dimer be chosen independently as empty or full?
:::

:::exercise
id: ex-ssh-chain-global-03
difficulty: intermediate
---
Explain why a dimer-closed state is annihilated by every nonzero hopping term.
:::

:::exercise
id: ex-ssh-chain-global-04
difficulty: intermediate
---
What is the total zero energy of a tensor product of local zero modes?
:::

## Answers

:::answer
for: ex-ssh-chain-global-01
---
There are `2^M = 2^3 = 8` dimer choices and `4` edge choices, so `32` states.
:::

:::answer
for: ex-ssh-chain-global-02
---
The dimers are disjoint and the edge sites decouple at `v = 0`.
:::

:::answer
for: ex-ssh-chain-global-03
---
If the annihilated site is empty, the term is zero; if it is occupied, its
dimer partner is also occupied, so creation is blocked.
:::

:::answer
for: ex-ssh-chain-global-04
---
The energy is `0 + ... + 0 = 0`.
:::

## Common misconceptions

- **Not every zero mode is dimer-closed.** This chapter gives a large
  tensor-product family, not necessarily the full zero-mode space.
- **The family is not one state.** It has `2^(M+2)` states.
- **The `±w` tensor sectors are not formalized here.** Only the zero-energy
  tensor sector is proved.
- **No thermodynamic limit is taken.**

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter supplies the global zero-energy tensor-product sector of the
unified chain. It completes the finite-chain zero-mode story at the level of
tensor products.
