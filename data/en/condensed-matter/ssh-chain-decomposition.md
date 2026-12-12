---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-decomposition
slug: ssh-chain-decomposition
mechanism_ref: mechanisms/cm-ssh-chain-decomposition.json
lang: en
title: Local dimer operator decomposition
subtitle: Writing the v = 0 Hamiltonian as a sum of independent dimer blocks
part: 3
part_title: Many-body foundations
order: 21
reading_minutes: 14
prerequisites:
  - cm-ssh-chain
  - cm-ssh-chain-global-zero
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain
  - cm-ssh-chain-global-zero
---

## What this chapter asks

Can the unified SSH Hamiltonian at `v = 0` be written as a sum of independent
local dimer operators? Does the same decomposition hold after second
quantization? This is the operator-level prerequisite for global energy
additivity.

This chapter proves both decompositions.

## Learning objectives

After this chapter, a reader should be able to:

1. write a local dimer matrix;
2. state the single-particle decomposition;
3. explain why second quantization preserves finite sums;
4. state the Fock-space decomposition;
5. identify the remaining tensor-product step.

## Prerequisites

- the unified chain from `cm-ssh-chain`;
- the support of the `v = 0` Hamiltonian on dimer pairs;
- the finite second-quantization construction.

## Physical picture

At `v = 0`, the only nonzero hoppings are inside the dimers

`(2m+1, 2m+2)`.

Therefore the single-particle Hamiltonian is the sum of local two-by-two dimer
blocks:

`H(0,w) = ∑_m H_m`.

Second quantization is linear in the single-particle matrix, so the Fock
Hamiltonian is the sum of local Fock lifts:

`H_F(0,w) = ∑_m H_F,m`.

This is still an operator-level statement. The next M2b step is to define
global product states and prove that the energy of a product is the sum of the
local block energies.

## Definitions

:::definition
id: def-ssh-chain-local-dimer-operator
lean_target: LoomSciPhys/SSHChainDecomposition.lean
---
For `m : Fin M`, the local dimer matrix `H_m` has entries `w` at

`(2m+1, 2m+2)` and `(2m+2, 2m+1)`,

and zero elsewhere.
:::

## Theorems

:::theorem
id: thm-ssh-chain-hamiltonian-v0-decomposition
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainDecomposition.lean
lean_target: LoomSciPhys/SSHChainDecomposition.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
dependencies:
  - def-ssh-chain-local-dimer-operator
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The single-particle Hamiltonian decomposes as

`H(0,w) = ∑_m H_m`.
:::

:::theorem
id: thm-ssh-chain-fock-hamiltonian-v0-decomposition
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainDecomposition.lean
lean_target: LoomSciPhys/SSHChainDecomposition.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - Second quantization is linear in the single-particle matrix.
dependencies:
  - thm-ssh-chain-hamiltonian-v0-decomposition
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The Fock Hamiltonian decomposes as

`H_F(0,w) = ∑_m secondQuantized(H_m)`.
:::

## Proof sketches

**Single-particle decomposition.** A matrix entry of `H(0,w)` is nonzero only
when the row and column are the two sites of one dimer. The sum of the local
dimer matrices then has exactly the same entry.

**Fock decomposition.** The map `h ↦ secondQuantized h` is linear in the
single-particle matrix. Applying it to the finite sum of local dimer matrices
gives the sum of local Fock lifts.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainDecomposition.lean`. It defines
`sshChainLocalDimer`, proves the single-particle decomposition, proves
linearity of `secondQuantized` in a finite matrix sum, and derives the Fock
decomposition.

This chapter does not yet define global product states. That is the next M2b
step.

## Exercises

:::exercise
id: ex-ssh-chain-decomp-01
difficulty: basic
---
Write the local dimer matrix `H_m`.
:::

:::exercise
id: ex-ssh-chain-decomp-02
difficulty: basic
---
How many local dimer blocks are there?
:::

:::exercise
id: ex-ssh-chain-decomp-03
difficulty: intermediate
---
Why is the single-particle Hamiltonian a sum of local blocks at `v = 0`?
:::

:::exercise
id: ex-ssh-chain-decomp-04
difficulty: intermediate
---
Why does second quantization preserve the sum?
:::

## Answers

:::answer
for: ex-ssh-chain-decomp-01
---
`H_m` has entries `w` at `(2m+1,2m+2)` and `(2m+2,2m+1)`, zero elsewhere.
:::

:::answer
for: ex-ssh-chain-decomp-02
---
There are `M` local dimer blocks.
:::

:::answer
for: ex-ssh-chain-decomp-03
---
At `v = 0`, every nonzero hopping is inside one dimer, and different dimers are
disjoint.
:::

:::answer
for: ex-ssh-chain-decomp-04
---
`secondQuantized` is linear in the single-particle matrix coefficients.
:::

## Common misconceptions

- **Operator decomposition is not yet state additivity.** Product states must
  still be defined.
- **The local blocks are not coupled at `v = 0`.** They are independent.
- **No thermodynamic limit is taken.**
- **The `±w` tensor product is not yet formalized.** This chapter supplies the
  operator-level prerequisite.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter supplies the operator-level decomposition for M2b.2, where global
product states and energy additivity will be formalized.
