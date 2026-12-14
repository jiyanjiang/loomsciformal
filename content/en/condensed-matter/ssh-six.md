---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-six
slug: ssh-six
mechanism_ref: mechanisms/cm-ssh-six.json
lang: en
title: Six-site SSH open chain
subtitle: Extending the finite chain, its Fock lift, and its edge modes
part: 3
part_title: Many-body foundations
order: 11
reading_minutes: 18
prerequisites:
  - cm-ssh
  - cm-ssh-second-quantized
  - cm-ssh-spectrum
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh
  - cm-ssh-second-quantized
---

## What this chapter asks

How does the four-site SSH construction extend to a six-site open chain? Does
the alternating hopping pattern still have chiral symmetry? Does the Fock lift
still remember the single-particle matrix, conserve particle number, and
produce edge zero modes at `v = 0`?

This chapter answers those questions for the six-site chain with hoppings
`v, w, v, w, v`.

## Learning objectives

After this chapter, a reader should be able to:

1. write the six-site SSH Hamiltonian;
2. identify the six-site chiral operator;
3. state the chiral symmetry `Γ H Γ = -H`;
4. lift the Hamiltonian to the 64-dimensional Fock space;
5. state the one-particle-sector equivalence;
6. identify the left and right edge zero modes at `v = 0`;
7. state the six-mode sector dimensions `1,6,15,20,15,6,1`.

## Prerequisites

- the four-site SSH chain from `cm-ssh`;
- the second-quantized SSH construction from `cm-ssh-second-quantized`;
- the number-sector structure from `cm-ssh-spectrum`.

## Physical picture

The six-site open SSH chain has alternating hoppings

`v, w, v, w, v`.

Its single-particle Hamiltonian is a six-by-six matrix with nonzero entries only
on the five nearest-neighbor bonds. The chiral operator is

`Γ = diag(1, -1, 1, -1, 1, -1)`.

Because every bond connects sites of opposite parity, conjugation by `Γ`
changes the sign of every hopping:

`Γ H Γ = -H`.

At `v = 0`, the chain decouples into three dimers plus two isolated edge
sites. The edge states at sites `0` and `5` are exact single-particle zero
modes. Their one-particle Fock images are exact zero modes of the
second-quantized Hamiltonian.

The six-mode Fock space has dimension `2^6 = 64`. The particle-number sectors
have dimensions

`1, 6, 15, 20, 15, 6, 1`.

The Fock Hamiltonian is Hermitian for real hoppings and commutes with the total
number operator, just as in the four-site case.

This chapter does not compute the full many-body spectrum and does not take a
thermodynamic limit.

## Definitions

:::definition
id: def-ssh-six-hamiltonian
lean_target: LoomSciPhys/SSHSix.lean
---
The six-site open SSH Hamiltonian is

`H_6(v,w) = v(|0><1| + |1><0|) + w(|1><2| + |2><1|)
+ v(|2><3| + |3><2|) + w(|3><4| + |4><3|)
+ v(|4><5| + |5><4|)`.

It is a six-by-six matrix acting on `C^6`.
:::

:::definition
id: def-ssh-six-chiral
lean_target: LoomSciPhys/SSHSix.lean
---
The six-site chiral operator is

`Γ_6 = diag(1, -1, 1, -1, 1, -1)`.

It satisfies `Γ_6^2 = I` and anticommutes with the six-site SSH Hamiltonian.
:::

:::definition
id: def-ssh-six-fock-hamiltonian
lean_target: LoomSciPhys/SSHSix.lean
---
The second-quantized six-site Hamiltonian is

`H_F,6(v,w) = ∑_{i,j} H_6(v,w)_ij c_i† c_j`

on the six-mode Fock space of dimension 64.
:::

## Theorems

:::theorem
id: thm-ssh-six-hamiltonian-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The chain has six sites with open boundary conditions.
  - The hopping amplitudes v and w are real.
dependencies:
  - def-ssh-six-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For real `v` and `w`, the six-site SSH Hamiltonian is Hermitian.
:::

:::theorem
id: thm-ssh-six-chiral-symmetry
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The chain has six sites with open boundary conditions.
  - The chiral operator is diag(1,-1,1,-1,1,-1).
dependencies:
  - def-ssh-six-chiral
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The six-site chiral operator satisfies

`Γ_6 H_6(v,w) Γ_6 = -H_6(v,w)`.
:::

:::theorem
id: thm-ssh-six-fock-one-particle
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The second-quantized Hamiltonian is H_F,6 = sum H_6,ij c_i† c_j.
  - The one-particle embedding is ψ ↦ sum ψ_i |{i}>.
dependencies:
  - def-ssh-six-fock-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For every single-particle vector `ψ ∈ C^6`,

`H_F,6(v,w) ι(ψ) = ι(H_6(v,w) ψ)`.

Thus the one-particle sector is exactly the six-site SSH matrix.
:::

:::theorem
id: thm-ssh-six-fock-zero-modes
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The chain has six sites with open boundary conditions.
  - The outer hopping v is zero.
  - The left and right edge states are sites 0 and 5.
dependencies:
  - thm-ssh-six-fock-one-particle
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, the Fock states `|{0}>` and `|{5}>` are exact zero
modes:

`H_F,6(0,w) |{0}> = 0`, `H_F,6(0,w) |{5}> = 0`.
:::

:::theorem
id: thm-ssh-six-fock-number-conservation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The six-site Fock Hamiltonian is the non-interacting lift of H_6.
  - \hat N is the total occupation number operator.
dependencies:
  - def-ssh-six-fock-hamiltonian
source_refs:
  - negele-ormsby-1988
---
**Statement.** The total number operator commutes with the six-site Fock
Hamiltonian:

`\hat N H_F,6(v,w) = H_F,6(v,w) \hat N`.
:::

:::theorem
id: thm-ssh-six-fock-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The six-site Fock Hamiltonian is the non-interacting lift of H_6.
  - The hoppings v and w are real.
dependencies:
  - thm-ssh-six-hamiltonian-hermitian
  - def-ssh-six-fock-hamiltonian
source_refs:
  - asboth-2016
---
**Statement.** For real `v` and `w`, the six-site Fock Hamiltonian is
Hermitian.
:::

:::theorem
id: thm-ssh-six-fock-sector-dimensions
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSix.lean
lean_target: LoomSciPhys/SSHSix.lean
assumptions:
  - The Fock space has six modes.
  - The k-particle sector is indexed by Finset (Fin 6) with cardinality k.
dependencies:
  - def-ssh-six-fock-hamiltonian
source_refs:
  - negele-ormsby-1988
---
**Statement.** The `k`-particle sector has dimension

`dim F_6^(k) = Nat.choose 6 k`.

In particular, the dimensions are `1, 6, 15, 20, 15, 6, 1`.
:::

## Proof sketches

**Hermiticity.** The matrix has real symmetric hopping entries. Checking the
six-by-six entries proves `H_6† = H_6` for real `v,w`.

**Chiral symmetry.** Every nonzero entry connects an even site to an odd site.
Conjugating by `diag(1,-1,1,-1,1,-1)` changes the sign of each hopping.

**One-particle sector.** The general second-quantization theorem applies:
`c_i† c_j |{j}> = |{i}>`, so `H_F,6` acts on the one-particle sector exactly
like `H_6`.

**Edge zero modes.** At `v = 0`, the first and last rows of `H_6 ψ = 0` impose
`ψ_1 = 0` and `ψ_4 = 0`. The edge vectors `|0>` and `|5>` are therefore exact
zero modes. The Fock images follow from the one-particle equivalence.

**Number conservation.** Every bilinear `c_i† c_j` removes one particle and
creates one, so it preserves occupation cardinality. The total number operator
is diagonal, hence commutes with the sum.

**Sector dimensions.** Choosing `k` occupied modes out of six gives
`Nat.choose 6 k`.

## Formalization notes

The Lean file is `LoomSciPhys/SSHSix.lean`. It defines the six-site matrix,
the chiral operator, the edge zero-mode vectors, and the Fock lift. It proves
Hermiticity, chiral symmetry, the one-particle-sector theorem, the edge zero
modes, number conservation, Fock Hermiticity, and the sector dimensions.

The proofs are finite-dimensional. The Fock lift uses the generic
`secondQuantized` construction; the six-site-specific work is in the explicit
matrix and zero-mode computations.

## Exercises

:::exercise
id: ex-ssh-six-01
difficulty: basic
---
Write the six-site hopping pattern and the dimension of the Fock space.
:::

:::exercise
id: ex-ssh-six-02
difficulty: basic
---
What is the chiral operator for the six-site chain?
:::

:::exercise
id: ex-ssh-six-03
difficulty: intermediate
---
At `v = 0`, why are sites `0` and `5` decoupled from the rest of the chain?
:::

:::exercise
id: ex-ssh-six-04
difficulty: intermediate
---
List the dimensions of the seven particle-number sectors.
:::

## Answers

:::answer
for: ex-ssh-six-01
---
The hoppings are `v,w,v,w,v`. The Fock space has `2^6 = 64` states.
:::

:::answer
for: ex-ssh-six-02
---
`Γ_6 = diag(1,-1,1,-1,1,-1)`.
:::

:::answer
for: ex-ssh-six-03
---
The bond `0–1` has hopping `v = 0`, and the bond `4–5` has hopping `v = 0`.
Thus site `0` and site `5` have no coupling to their neighbors.
:::

:::answer
for: ex-ssh-six-04
---
The dimensions are `1, 6, 15, 20, 15, 6, 1` for particle numbers
`0,1,2,3,4,5,6`.
:::

## Common misconceptions

- **The six-site chain is not two copies of the four-site chain.** It is a
  single open chain with five bonds.
- **The Fock space is 64-dimensional.** It is not 6-dimensional.
- **The edge zero modes are one-particle states.** They are not a full
  many-body degeneracy theorem.
- **No thermodynamic limit is taken.** The chain still has six sites.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.
- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.

## Related nodes

This chapter extends `cm-ssh` and `cm-ssh-second-quantized` to six sites. It
shows that the four-site construction is not accidental: the chiral symmetry,
one-particle sector, edge zero modes, number conservation, Hermiticity, and
sector dimensions all persist.
