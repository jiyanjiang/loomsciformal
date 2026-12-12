---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-local-block
slug: ssh-chain-local-block
mechanism_ref: mechanisms/cm-ssh-chain-local-block.json
lang: en
title: Local Fock block spectrum and energy additivity
subtitle: The complete 0, w, -w, 0 dimer block
part: 3
part_title: Many-body foundations
order: 20
reading_minutes: 13
prerequisites:
  - cm-ssh-chain-fock-dimer
  - cm-ssh-chain-fock-dimer-block
  - cm-ssh-chain-global-zero
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain-fock-dimer
  - cm-ssh-chain-global-zero
---

## What this chapter asks

What is the complete local Fock block spectrum of one dimer at `v = 0`? How do
the vacuum, one-particle, and two-particle states fit together? What is the
energy additivity rule inside a block?

This chapter bundles the local block into a single spectral statement:

`0, w, -w, 0`.

## Learning objectives

After this chapter, a reader should be able to:

1. list the four local dimer Fock states;
2. state the complete local spectrum `0,w,-w,0`;
3. explain the energy pairing `w + (-w) = 0`;
4. distinguish the local block from the global tensor-product spectrum.

## Prerequisites

- the Fock one-particle dimer states from `cm-ssh-chain-fock-dimer`;
- the two-particle dimer zero mode from `cm-ssh-chain-fock-dimer-block`;
- the global zero-mode family from `cm-ssh-chain-global-zero`.

## Physical picture

At `v = 0`, one dimer contributes four Fock states:

`|0>`, `d_+`, `d_-`, `|2m+1,2m+2>`.

Their energies are:

```text
|0>                    0
d_+                    w
d_-                    -w
|2m+1,2m+2>            0
```

Thus the local block spectrum is

`0, w, -w, 0`.

The two one-particle energies add to zero, and the two zero-energy states are
the local vacuum and the fully occupied dimer. The global zero-mode family is
obtained by choosing each dimer independently in one of its local zero-energy
states and choosing the edge occupations freely.

This chapter formalizes the complete local block spectrum. The full `±w`
cross-dimer tensor decomposition remains part of the remaining M2 work.

## Definitions

:::definition
id: def-ssh-chain-local-fock-block
lean_target: LoomSciPhys/SSHChainFockDimer.lean
---
The local dimer Fock block is spanned by

`|0>`, `d_+(m)`, `d_-(m)`, `|2m+1,2m+2>`.

Its eigenvalues are `0, w, -w, 0`.
:::

## Theorems

:::theorem
id: thm-ssh-chain-fock-dimer-block-spectrum
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainFockDimer.lean
lean_target: LoomSciPhys/SSHChainFockDimer.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - m < M.
dependencies:
  - def-ssh-chain-local-fock-block
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The local dimer Fock block has the complete spectrum

`0, w, -w, 0`.

Explicitly, the vacuum and the fully occupied dimer are zero modes, while
`d_+(m)` and `d_-(m)` have energies `w` and `-w`.
:::

## Proof sketches

Combine:

- the vacuum zero-mode theorem;
- the Fock symmetric dimer eigenvalue `w`;
- the Fock antisymmetric dimer eigenvalue `-w`;
- the fully occupied dimer zero-mode theorem.

These four statements cover the four states of the local block.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainFockDimer.lean`. The theorem
`sshChain_fock_dimer_block_spectrum` bundles the four local spectral
statements into one conjunction.

The global zero-energy tensor-product family is handled separately in
`cm-ssh-chain-global-zero`.

## Exercises

:::exercise
id: ex-ssh-chain-local-01
difficulty: basic
---
List the four local dimer Fock states.
:::

:::exercise
id: ex-ssh-chain-local-02
difficulty: basic
---
Write the local block spectrum.
:::

:::exercise
id: ex-ssh-chain-local-03
difficulty: intermediate
---
Explain the energy pairing `w + (-w) = 0`.
:::

:::exercise
id: ex-ssh-chain-local-04
difficulty: intermediate
---
Which local states are zero modes?
:::

## Answers

:::answer
for: ex-ssh-chain-local-01
---
`|0>`, `d_+(m)`, `d_-(m)`, `|2m+1,2m+2>`.
:::

:::answer
for: ex-ssh-chain-local-02
---
`0, w, -w, 0`.
:::

:::answer
for: ex-ssh-chain-local-03
---
The two one-particle dimer eigenstates have opposite energies, so their sum is
zero.
:::

:::answer
for: ex-ssh-chain-local-04
---
The local vacuum and the fully occupied dimer state.
:::

## Common misconceptions

- **The local block is not fourfold degenerate.** Its spectrum is `0,w,-w,0`.
- **The local block is not the whole Fock space.** It is one tensor factor.
- **The global `±w` tensor decomposition is not yet formalized.** This chapter
  completes the local factor.
- **No thermodynamic limit is taken.**

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter completes the local Fock block factor. The global zero-energy
tensor family is in `cm-ssh-chain-global-zero`; the remaining M2 target is the
full `±w` cross-dimer tensor decomposition.
