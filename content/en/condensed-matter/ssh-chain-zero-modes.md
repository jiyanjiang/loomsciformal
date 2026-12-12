---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-zero-modes
slug: ssh-chain-zero-modes
mechanism_ref: mechanisms/cm-ssh-chain-zero-modes.json
lang: en
title: Exact one-particle zero-mode dimension
subtitle: Why the v = 0 unified chain has exactly two zero modes
part: 3
part_title: Many-body foundations
order: 15
reading_minutes: 15
prerequisites:
  - cm-ssh-chain
  - cm-ssh-chain-spectrum
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain
  - cm-ssh-chain-spectrum
---

## What this chapter asks

At `v = 0`, the unified chain has two edge zero modes. Are there any others?
What happens to the dimer sites `(1,2)`, `(3,4)`, ..., `(2M-1,2M)`? How does
this lift to the one-particle sector of the Fock space?

This chapter proves that every single-particle zero mode must vanish on all
non-edge sites. Combined with the two edge zero modes, this gives an exact
two-dimensional zero-mode space.

## Learning objectives

After this chapter, a reader should be able to:

1. write the dimer pairs of the `v = 0` chain;
2. explain why each dimer pair forces both components to vanish;
3. state that every zero mode is edge-supported;
4. lift the statement to the Fock one-particle sector;
5. conclude that the one-particle zero-mode space is two-dimensional.

## Prerequisites

- the unified chain from `cm-ssh-chain`;
- the block/zero-mode structure from `cm-ssh-chain-spectrum`;
- the one-particle embedding from `cm-ssh-second-quantized`.

## Physical picture

At `v = 0`, the unified chain has hoppings

`0, w, 0, w, ..., 0`.

The non-edge sites form the disjoint dimers

`(1,2), (3,4), ..., (2M-1,2M)`.

Each dimer contributes the two-by-two block

`[[0, w], [w, 0]]`,

whose only zero vector is zero (for `w ≠ 0`). Therefore a zero mode cannot
have support on any dimer site. It must be supported only on the edge sites

`0` and `2M+1`.

The two edge states are actual zero modes, so the single-particle zero-mode
space is exactly

`span {|0>, |2M+1>}`,

which is two-dimensional.

The same statement holds in the one-particle sector of the Fock space, whose
zero modes are exactly

`span {|{0}>, |{2M+1}>}`.

This chapter does not compute the nonzero dimer eigenvalues or the full
many-body spectrum.

## Definitions

:::definition
id: def-ssh-chain-dimer-pairs
lean_target: LoomSciPhys/SSHChainZeroModes.lean
---
For `m = 0, ..., M-1`, the dimer pair is

`(2m+1, 2m+2)`.

At `v = 0`, the only nonzero hoppings are the `w` bonds inside these pairs.
:::

:::definition
id: def-ssh-chain-one-particle-zero-mode
lean_target: LoomSciPhys/SSHChainZeroModes.lean
---
A single-particle zero mode is a vector `ψ ∈ C^(2M+2)` satisfying

`H(0,w) ψ = 0`.

A Fock one-particle zero mode is a vector `ψ` whose embedding `ι(ψ)` is
annihilated by `H_F(0,w)`.
:::

## Theorems

:::theorem
id: thm-ssh-chain-one-particle-zero-modes-are-edge
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainZeroModes.lean
lean_target: LoomSciPhys/SSHChainZeroModes.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - The dimer hopping w is nonzero.
  - H(0,w) ψ = 0.
dependencies:
  - def-ssh-chain-dimer-pairs
  - def-ssh-chain-one-particle-zero-mode
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** Every single-particle zero mode vanishes on every dimer site:

`H(0,w) ψ = 0  →  ψ(2m+1) = ψ(2m+2) = 0`

for all `m < M`.
:::

:::theorem
id: thm-ssh-chain-fock-one-particle-zero-modes-are-edge
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainZeroModes.lean
lean_target: LoomSciPhys/SSHChainZeroModes.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - The dimer hopping w is nonzero.
  - H_F(0,w) ι(ψ) = 0.
dependencies:
  - def-ssh-chain-one-particle-zero-mode
  - thm-ssh-chain-one-particle-zero-modes-are-edge
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** In the one-particle Fock sector, every zero mode has vanishing
dimer components:

`H_F(0,w) ι(ψ) = 0  →  ψ(2m+1) = ψ(2m+2) = 0`

for all `m < M`.
:::

## Proof sketches

**Single-particle case.** On row `2m+2`, the only nonzero hopping is the `w`
bond to `2m+1`; hence

`(Hψ)(2m+2) = w ψ(2m+1)`.

On row `2m+1`, the only nonzero hopping is the `w` bond to `2m+2`; hence

`(Hψ)(2m+1) = w ψ(2m+2)`.

If `Hψ = 0` and `w ≠ 0`, both components vanish.

**Fock one-particle case.** The one-particle equivalence gives

`H_F(0,w) ι(ψ) = ι(H(0,w) ψ)`.

The embedding is injective, so `H_F ι(ψ) = 0` implies `H ψ = 0`; then apply the
single-particle result.

**Exact dimension.** The two edge states are zero modes (proved in
`cm-ssh-chain-spectrum`), and every zero mode is supported on the edge sites.
Therefore the zero-mode space is exactly two-dimensional.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainZeroModes.lean`. It proves the row
formulas for the dimer pairs, the single-particle vanishing theorem, and the
Fock one-particle vanishing theorem.

The proof uses `w ≠ 0` to cancel the dimer hopping. The edge zero modes
themselves are imported from the earlier unified-chain construction.

## Exercises

:::exercise
id: ex-ssh-chain-zero-01
difficulty: basic
---
List the dimer pairs for `M = 3`.
:::

:::exercise
id: ex-ssh-chain-zero-02
difficulty: basic
---
Write the two-by-two dimer block at `v = 0`.
:::

:::exercise
id: ex-ssh-chain-zero-03
difficulty: intermediate
---
Why does `w ≠ 0` imply both components of a dimer vanish in a zero mode?
:::

:::exercise
id: ex-ssh-chain-zero-04
difficulty: intermediate
---
Why is the one-particle zero-mode space exactly two-dimensional?
:::

## Answers

:::answer
for: ex-ssh-chain-zero-01
---
For `M=3`, the pairs are `(1,2)`, `(3,4)`, and `(5,6)`. The chain has eight
sites, with edge sites `0` and `7`.
:::

:::answer
for: ex-ssh-chain-zero-02
---
The block is `[[0, w], [w, 0]]`.
:::

:::answer
for: ex-ssh-chain-zero-03
---
The two equations are `w ψ_odd = 0` and `w ψ_even = 0`. Since `w ≠ 0`, both
components must vanish.
:::

:::answer
for: ex-ssh-chain-zero-04
---
Every zero mode is supported only on the two edge sites, and both edge states
are zero modes. Hence the zero-mode space is exactly their two-dimensional
span.
:::

## Common misconceptions

- **There are no dimer zero modes.** The dimer block is invertible for
  `w ≠ 0`.
- **The edge modes are not the whole Fock space.** They span a two-dimensional
  one-particle subspace.
- **The statement requires `w ≠ 0`.** If `w = 0`, the whole chain decouples.
- **No full many-body spectrum is computed.** Only the one-particle zero-mode
  space is identified.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.
- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.

## Related nodes

This chapter completes the `v = 0` zero-mode analysis of the unified chain by
proving that the one-particle zero-mode space is exactly two-dimensional. The
next step is the nonzero dimer spectrum or an interacting extension.
