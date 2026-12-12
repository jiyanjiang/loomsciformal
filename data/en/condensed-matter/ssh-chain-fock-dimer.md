---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-fock-dimer
slug: ssh-chain-fock-dimer
mechanism_ref: mechanisms/cm-ssh-chain-fock-dimer.json
lang: en
title: Fock dimer spectrum and tensor-product building blocks
subtitle: One-particle dimer excitations with energies w and -w
part: 3
part_title: Many-body foundations
order: 17
reading_minutes: 13
prerequisites:
  - cm-ssh-chain-dimer-spectrum
  - cm-ssh-second-quantized
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain-dimer-spectrum
  - cm-ssh-chain
---

## What this chapter asks

How do the single-particle dimer eigenstates lift to the Fock space? What are
their many-body energies? How does this fit into the tensor-product structure
of the many-body spectrum at `v = 0`?

This chapter proves that the Fock lifts of the symmetric and antisymmetric
dimer combinations are one-particle eigenstates with energies `w` and `-w`.

## Learning objectives

After this chapter, a reader should be able to:

1. define the Fock symmetric and antisymmetric dimer states;
2. state their energies `w` and `-w`;
3. explain why the one-particle embedding is linear;
4. describe the local dimer Fock block as a tensor-product factor.

## Prerequisites

- the single-particle dimer spectrum from `cm-ssh-chain-dimer-spectrum`;
- the one-particle embedding and second quantization from
  `cm-ssh-second-quantized`.

## Physical picture

At `v = 0`, each dimer contributes a four-dimensional Fock block:

`|0>`, `|2m+1>`, `|2m+2>`, `|2m+1,2m+2>`.

The one-particle combinations

`d_+(m) = |2m+1> + |2m+2>`,
`d_-(m) = |2m+1> - |2m+2>`

are eigenstates with energies `w` and `-w`. Their Fock lifts are

`ι(d_+(m))`, `ι(d_-(m))`.

The vacuum and the fully occupied dimer state are zero modes of the local
dimer Hamiltonian. Thus the local dimer Fock block has eigenvalues

`0, w, -w, 0`.

This chapter formalizes the two one-particle eigenvalues `±w`. The
two-particle zero mode and the full tensor-product decomposition are left for
a later layer.

## Definitions

:::definition
id: def-ssh-chain-fock-dimer-plus
lean_target: LoomSciPhys/SSHChainFockDimer.lean
---
The Fock symmetric dimer state is

`ι(d_+(m)) = ∑_i d_+(m)_i |{i}>`.
:::

:::definition
id: def-ssh-chain-fock-dimer-minus
lean_target: LoomSciPhys/SSHChainFockDimer.lean
---
The Fock antisymmetric dimer state is

`ι(d_-(m)) = ∑_i d_-(m)_i |{i}>`.
:::

## Theorems

:::theorem
id: thm-ssh-chain-fock-dimer-plus
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainFockDimer.lean
lean_target: LoomSciPhys/SSHChainFockDimer.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - m < M.
dependencies:
  - def-ssh-chain-fock-dimer-plus
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The Fock symmetric dimer state is an eigenstate with energy `w`:

`H_F(0,w) ι(d_+(m)) = w ι(d_+(m))`.
:::

:::theorem
id: thm-ssh-chain-fock-dimer-minus
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainFockDimer.lean
lean_target: LoomSciPhys/SSHChainFockDimer.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - m < M.
dependencies:
  - def-ssh-chain-fock-dimer-minus
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The Fock antisymmetric dimer state is an eigenstate with energy
`-w`:

`H_F(0,w) ι(d_-(m)) = -w ι(d_-(m))`.
:::

## Proof sketches

The one-particle-sector theorem gives

`H_F(0,w) ι(ψ) = ι(H(0,w) ψ)`.

Applying it to `d_+(m)` and `d_-(m)`, and using the single-particle dimer
eigenpairs

`H d_+(m) = w d_+(m)`, `H d_-(m) = -w d_-(m)`,

gives the two Fock eigenstate statements. Linearity of `ι` supplies the scalar
factor.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainFockDimer.lean`. It defines the two Fock
dimer states, proves linearity of the one-particle embedding, and proves the
two eigenstate theorems.

The two-particle full dimer zero mode and the complete tensor-product
decomposition are not formalized in this chapter.

## Exercises

:::exercise
id: ex-ssh-chain-fock-dimer-01
difficulty: basic
---
List the four states of one dimer Fock block.
:::

:::exercise
id: ex-ssh-chain-fock-dimer-02
difficulty: basic
---
What are the energies of the Fock `d_+` and `d_-` states?
:::

:::exercise
id: ex-ssh-chain-fock-dimer-03
difficulty: intermediate
---
Why is the one-particle embedding linear?
:::

:::exercise
id: ex-ssh-chain-fock-dimer-04
difficulty: intermediate
---
What are the eigenvalues of the local dimer Fock block?
:::

## Answers

:::answer
for: ex-ssh-chain-fock-dimer-01
---
`|0>`, `|2m+1>`, `|2m+2>`, `|2m+1,2m+2>`.
:::

:::answer
for: ex-ssh-chain-fock-dimer-02
---
`d_+` has energy `w`; `d_-` has energy `-w`.
:::

:::answer
for: ex-ssh-chain-fock-dimer-03
---
It is a finite sum with constant coefficients, so it respects scalar
multiplication and addition.
:::

:::answer
for: ex-ssh-chain-fock-dimer-04
---
The local block has eigenvalues `0, w, -w, 0`.
:::

## Common misconceptions

- **The dimer Fock block is not fourfold degenerate.** Its eigenvalues are
  `0, w, -w, 0`.
- **The one-particle dimer states are not site basis states.** They are
  symmetric and antisymmetric combinations.
- **The full tensor-product decomposition is not proved here.** Only the
  one-particle factors are formalized.
- **No thermodynamic limit is taken.**

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter lifts the dimer eigenpairs of `cm-ssh-chain-dimer-spectrum` to
the Fock space. It supplies the one-particle tensor-product factors for the
many-body spectrum at `v = 0`.
