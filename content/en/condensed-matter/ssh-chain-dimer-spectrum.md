---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-dimer-spectrum
slug: ssh-chain-dimer-spectrum
mechanism_ref: mechanisms/cm-ssh-chain-dimer-spectrum.json
lang: en
title: Nonzero dimer spectrum of the unified SSH chain
subtitle: The exact w and -w eigenpairs at v = 0
part: 3
part_title: Many-body foundations
order: 16
reading_minutes: 13
prerequisites:
  - cm-ssh-chain
  - cm-ssh-chain-zero-modes
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain
  - cm-ssh-chain-zero-modes
---

## What this chapter asks

At `v = 0`, the non-edge sites of the unified chain form the dimers
`(1,2), (3,4), ..., (2M-1,2M)`. What are the eigenvectors and eigenvalues of
each dimer block? Together with the two edge zero modes, does this give the
complete single-particle spectrum?

This chapter proves the exact dimer eigenpairs `±w`.

## Learning objectives

After this chapter, a reader should be able to:

1. write the two-by-two dimer block;
2. define the symmetric and antisymmetric dimer combinations;
3. state their eigenvalues `w` and `-w`;
4. explain why the single-particle spectrum at `v = 0` is two zero modes plus
   `M` pairs of `±w` modes.

## Prerequisites

- the unified chain from `cm-ssh-chain`;
- the exact zero-mode analysis from `cm-ssh-chain-zero-modes`.

## Physical picture

At `v = 0`, the chain has only the `w` hoppings inside the dimer pairs

`(2m+1, 2m+2)`.

Each pair contributes the block

`[[0, w], [w, 0]]`.

The symmetric combination

`|2m+1> + |2m+2>`

is an eigenvector with eigenvalue `w`, and the antisymmetric combination

`|2m+1> - |2m+2>`

is an eigenvector with eigenvalue `-w`.

The edge sites `0` and `2M+1` contribute the two zero modes. Therefore the
single-particle spectrum at `v = 0` is

`0, 0, w, -w, ..., w, -w`,

with `M` pairs of `±w` and exactly two zero modes.

This chapter does not compute the many-body spectrum or the interacting
extension.

## Definitions

:::definition
id: def-ssh-chain-dimer-plus
lean_target: LoomSciPhys/SSHChainDimerSpectrum.lean
---
For `m < M`, the symmetric dimer vector is

`d_+(m) = |2m+1> + |2m+2>`.
:::

:::definition
id: def-ssh-chain-dimer-minus
lean_target: LoomSciPhys/SSHChainDimerSpectrum.lean
---
For `m < M`, the antisymmetric dimer vector is

`d_-(m) = |2m+1> - |2m+2>`.
:::

## Theorems

:::theorem
id: thm-ssh-chain-dimer-plus
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainDimerSpectrum.lean
lean_target: LoomSciPhys/SSHChainDimerSpectrum.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - m < M.
dependencies:
  - def-ssh-chain-dimer-plus
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The symmetric dimer vector is an eigenvector with eigenvalue
`w`:

`H(0,w) d_+(m) = w d_+(m)`.
:::

:::theorem
id: thm-ssh-chain-dimer-minus
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainDimerSpectrum.lean
lean_target: LoomSciPhys/SSHChainDimerSpectrum.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - m < M.
dependencies:
  - def-ssh-chain-dimer-minus
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The antisymmetric dimer vector is an eigenvector with eigenvalue
`-w`:

`H(0,w) d_-(m) = -w d_-(m)`.
:::

## Proof sketches

On the dimer sites, the `v = 0` Hamiltonian acts by

`H |2m+1> = w |2m+2>`, `H |2m+2> = w |2m+1>`.

Therefore

`H (|2m+1> + |2m+2>) = w (|2m+2> + |2m+1>)`,

and

`H (|2m+1> - |2m+2>) = w (|2m+2> - |2m+1>)
= -w (|2m+1> - |2m+2>)`.

The edge zero modes are proved separately in `cm-ssh-chain-zero-modes`.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainDimerSpectrum.lean`. It defines the
symmetric and antisymmetric dimer vectors and proves the two eigenpair
statements.

The proof uses column formulas for the `v = 0` chain: the odd column maps to
`w` times the even site, and the even column maps to `w` times the odd site.

## Exercises

:::exercise
id: ex-ssh-chain-dimer-01
difficulty: basic
---
Write the two-by-two block for one dimer.
:::

:::exercise
id: ex-ssh-chain-dimer-02
difficulty: basic
---
What are the eigenvalues of `[[0,w],[w,0]]`?
:::

:::exercise
id: ex-ssh-chain-dimer-03
difficulty: intermediate
---
Verify that `|2m+1> + |2m+2>` is an eigenvector with eigenvalue `w`.
:::

:::exercise
id: ex-ssh-chain-dimer-04
difficulty: intermediate
---
Write the complete single-particle spectrum at `v = 0`.
:::

## Answers

:::answer
for: ex-ssh-chain-dimer-01
---
The block is `[[0,w],[w,0]]`.
:::

:::answer
for: ex-ssh-chain-dimer-02
---
The eigenvalues are `w` and `-w`.
:::

:::answer
for: ex-ssh-chain-dimer-03
---
The Hamiltonian swaps the two dimer sites and multiplies by `w`, so the
symmetric combination is unchanged up to the factor `w`.
:::

:::answer
for: ex-ssh-chain-dimer-04
---
Two zero modes from the edges, plus `M` pairs of `w` and `-w`.
:::

## Common misconceptions

- **The dimer block is not zero.** It has eigenvalues `±w`.
- **The edge modes are not the only single-particle states.** There are also
  the `2M` dimer modes.
- **The spectrum is not fully many-body.** This is the single-particle
  spectrum at `v = 0`.
- **The result requires the dimer pairing.** It is specific to the open chain
  with alternating hoppings.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter completes the `v = 0` single-particle spectrum of the unified
chain. The next step is the many-body spectral decomposition or an interacting
extension.
