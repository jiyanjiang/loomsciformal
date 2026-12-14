---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain
slug: ssh-chain
mechanism_ref: mechanisms/cm-ssh-chain.json
lang: en
title: Unified even-length SSH open chain
subtitle: A single construction for 2M+2 sites, Fock lift, and edge modes
part: 3
part_title: Many-body foundations
order: 12
reading_minutes: 20
prerequisites:
  - cm-ssh-six
  - cm-ssh-second-quantized
  - cm-ssh-spectrum
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-six
  - cm-ssh-second-quantized
---

## What this chapter asks

Can the four-site and six-site SSH constructions be written as one family? What
is the Hamiltonian for an open chain with `2M+2` sites and alternating hoppings
`v,w,v,w,...,v`? Does the chiral symmetry hold uniformly? Do the edge zero modes
survive for every `M`?

This chapter gives a single finite-chain definition and proves the structural
properties uniformly in `M`.

## Learning objectives

After this chapter, a reader should be able to:

1. write the unified even-length SSH Hamiltonian;
2. identify the alternating chiral operator;
3. state the uniform chiral symmetry;
4. identify the two edge zero modes at `v = 0`;
5. lift the chain to the `2^(2M+2)`-dimensional Fock space;
6. state the one-particle-sector equivalence and Fock zero modes;
7. state number conservation, Fock Hermiticity, and the sector dimensions.

## Prerequisites

- the six-site extension from `cm-ssh-six`;
- the second-quantized SSH construction from `cm-ssh-second-quantized`;
- the number-sector structure from `cm-ssh-spectrum`.

## Physical picture

The unified open chain has

`N = 2M + 2`

sites, indexed by `Fin (2M+2)`. Its hopping pattern is

`v, w, v, w, ..., v`.

The first and last bonds are `v`, so at `v = 0` the two edge sites decouple
from the rest of the chain. The chiral operator is the alternating diagonal
matrix

`Γ = diag(1, -1, 1, -1, ...)`.

Every bond connects an even site to an odd site, so

`Γ H Γ = -H`.

The second-quantized Hamiltonian is

`H_F = ∑_{i,j} H_ij c_i† c_j`

on the `2^(2M+2)`-dimensional Fock space. The one-particle sector is exactly
the single-particle chain. At `v = 0`, the edge one-particle states lift to
exact Fock-space zero modes.

The total number operator commutes with `H_F`, and the Fock Hamiltonian is
Hermitian for real hoppings. The `k`-particle sector has dimension
`Nat.choose (2M+2) k`.

This chapter does not compute the full many-body spectrum and does not take a
thermodynamic limit.

## Definitions

:::definition
id: def-ssh-chain-hamiltonian
lean_target: LoomSciPhys/SSHChain.lean
---
The unified even-length open SSH Hamiltonian on `Fin (2M+2)` is defined by
nearest-neighbor hoppings

`v, w, v, w, ..., v`.

Equivalently, `H_ij` is nonzero only when `|i-j| = 1`, and the bond from an
even site is `v` while the bond from an odd site is `w`.
:::

:::definition
id: def-ssh-chain-chiral
lean_target: LoomSciPhys/SSHChain.lean
---
The unified chiral operator is

`Γ = diag(1, -1, 1, -1, ...)`,

with entries `(-1)^i` on site `i`.
:::

:::definition
id: def-ssh-chain-fock-hamiltonian
lean_target: LoomSciPhys/SSHChain.lean
---
The unified Fock lift is

`H_F(v,w) = ∑_{i,j} H(v,w)_ij c_i† c_j`

on the `2M+2`-mode Fock space.
:::

## Theorems

:::theorem
id: thm-ssh-chain-hamiltonian-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The hopping amplitudes v and w are real.
dependencies:
  - def-ssh-chain-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For real `v` and `w`, the unified SSH Hamiltonian is Hermitian.
:::

:::theorem
id: thm-ssh-chain-chiral-symmetry
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The chiral operator is the alternating diagonal sign matrix.
dependencies:
  - def-ssh-chain-chiral
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The unified chiral operator satisfies

`Γ H(v,w) Γ = -H(v,w)`.
:::

:::theorem
id: thm-ssh-chain-zero-modes
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - The edge sites are 0 and 2M+1.
dependencies:
  - def-ssh-chain-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, the left and right edge one-particle states are
exact zero modes:

`H(0,w) |0> = 0`, `H(0,w) |2M+1> = 0`.
:::

:::theorem
id: thm-ssh-chain-fock-one-particle
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The Fock Hamiltonian is H_F = sum H_ij c_i† c_j.
  - The one-particle embedding is ψ ↦ sum ψ_i |{i}>.
dependencies:
  - def-ssh-chain-fock-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** On the one-particle sector,

`H_F(v,w) ι(ψ) = ι(H(v,w) ψ)`

for every `ψ ∈ C^(2M+2)`.
:::

:::theorem
id: thm-ssh-chain-fock-zero-modes
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
dependencies:
  - thm-ssh-chain-fock-one-particle
  - thm-ssh-chain-zero-modes
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, the edge one-particle Fock states are exact zero
modes:

`H_F(0,w) |{0}> = 0`, `H_F(0,w) |{2M+1}> = 0`.
:::

:::theorem
id: thm-ssh-chain-fock-number-conservation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The Fock Hamiltonian is the non-interacting lift of H.
  - \hat N is the total occupation number operator.
dependencies:
  - def-ssh-chain-fock-hamiltonian
source_refs:
  - negele-ormsby-1988
---
**Statement.** The total number operator commutes with `H_F`:

`\hat N H_F(v,w) = H_F(v,w) \hat N`.
:::

:::theorem
id: thm-ssh-chain-fock-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The Fock Hamiltonian is the non-interacting lift of H.
  - The hoppings v and w are real.
dependencies:
  - thm-ssh-chain-hamiltonian-hermitian
  - def-ssh-chain-fock-hamiltonian
source_refs:
  - asboth-2016
---
**Statement.** For real `v` and `w`, the unified Fock Hamiltonian is Hermitian.
:::

:::theorem
id: thm-ssh-chain-fock-sector-dimensions
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChain.lean
lean_target: LoomSciPhys/SSHChain.lean
assumptions:
  - The Fock space has 2M+2 modes.
  - The k-particle sector is indexed by Finset (Fin (2M+2)) with cardinality k.
dependencies:
  - def-ssh-chain-fock-hamiltonian
source_refs:
  - negele-ormsby-1988
---
**Statement.** The `k`-particle sector has dimension

`dim F_(2M+2)^(k) = Nat.choose (2M+2) k`.
:::

## Proof sketches

**Hermiticity.** The matrix is real symmetric for real `v,w`. The proof checks
the two adjacency cases and uses the reality of the coefficients.

**Chiral symmetry.** If `i` and `j` are adjacent, one is even and the other is
odd, so the product of their chiral signs is `-1`. If they are not adjacent,
the Hamiltonian entry is zero. Hence `Γ H Γ = -H` entrywise.

**Edge zero modes.** At `v = 0`, the only possible coupling from site `0` is
the bond `0–1`, whose hopping is `v = 0`. Similarly, the only possible coupling
from site `2M+1` is the bond `(2M)–(2M+1)`, also of strength `v = 0`. Hence
both edge vectors are zero modes.

**Fock lift.** The generic second-quantization theorem applies: on the
one-particle sector, `c_i† c_j |{j}> = |{i}>`. The edge zero modes lift through
the one-particle embedding.

**Number conservation and Hermiticity.** These are inherited from the generic
finite second-quantization properties.

**Sector dimensions.** The `k`-particle sector is the set of subsets of size
`k` in a `2M+2`-element set, so its cardinality is `Nat.choose (2M+2) k`.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChain.lean`. It defines the unified chain
Hamiltonian, the chiral operator, the edge zero modes, and the Fock lift. It
proves the eight statements displayed above.

The single-particle matrix is indexed by `Fin (2M+2)`. The chain length is
`2M+2` to ensure two nonempty edges. The Fock lift uses the generic
`secondQuantized` construction.

## Exercises

:::exercise
id: ex-ssh-chain-01
difficulty: basic
---
How many sites and bonds does the unified chain have?
:::

:::exercise
id: ex-ssh-chain-02
difficulty: basic
---
Write the chiral operator for `M = 2`.
:::

:::exercise
id: ex-ssh-chain-03
difficulty: intermediate
---
Why does the product of chiral signs on an adjacent pair equal `-1`?
:::

:::exercise
id: ex-ssh-chain-04
difficulty: intermediate
---
What are the edge site indices at `v = 0`?
:::

## Answers

:::answer
for: ex-ssh-chain-01
---
There are `2M+2` sites and `2M+1` nearest-neighbor bonds.
:::

:::answer
for: ex-ssh-chain-02
---
For `M=2`, there are six sites and
`Γ = diag(1,-1,1,-1,1,-1)`.
:::

:::answer
for: ex-ssh-chain-03
---
Adjacent indices have opposite parity, so one chiral sign is `+1` and the
other is `-1`; their product is `-1`.
:::

:::answer
for: ex-ssh-chain-04
---
The edge sites are `0` and `2M+1`.
:::

## Common misconceptions

- **The unified chain is not periodic.** It is an open chain.
- **The chain length is even by construction.** We use `2M+2` sites so both
  edges are present.
- **The edge zero modes are one-particle states.** They do not by themselves
  determine the full many-body spectrum.
- **No thermodynamic limit is taken.** `M` is a finite parameter.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.
- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.

## Related nodes

This chapter unifies the four-site and six-site constructions in
`cm-ssh` and `cm-ssh-six`. It gives a single finite-chain family with uniform
chiral symmetry, edge zero modes, and Fock structure.
