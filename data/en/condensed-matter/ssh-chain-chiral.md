---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-chiral
slug: ssh-chain-chiral
mechanism_ref: mechanisms/cm-ssh-chain-chiral.json
lang: en
title: Unified many-body chiral and particle-hole symmetry
subtitle: Chiral involution, spectral pairing, and antiunitary conjugation for 2M+2 sites
part: 3
part_title: Many-body foundations
order: 13
reading_minutes: 18
prerequisites:
  - cm-ssh-chain
  - cm-ssh-chiral
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain
  - cm-ssh-chiral
---

## What this chapter asks

How does the chiral symmetry of the unified `2M+2`-site SSH chain lift to the
finite Fock space? Does the spectral pairing `E ↔ -E` hold uniformly in `M`?
And how does complex conjugation produce an antiunitary particle-hole map for
real hoppings?

This chapter answers those questions for the unified chain family.

## Learning objectives

After this chapter, a reader should be able to:

1. define the unified Fock-space chiral operator;
2. explain why `U c_i U = (-1)^i c_i`;
3. state `U H_F U = -H_F` uniformly in `M`;
4. derive the spectral pairing `E ↔ -E`;
5. define the antiunitary particle-hole map `C = U · conj`;
6. state `C(H_F ψ) = -H_F(Cψ)` for real hoppings.

## Prerequisites

- the unified chain from `cm-ssh-chain`;
- the four-site chiral/particle-hole construction from `cm-ssh-chiral`;
- the finite second-quantization and realness lemmas.

## Physical picture

The unified chain has chiral signs

`γ_i = (-1)^i`.

The Fock-space lift is

`U |S> = (∏_{i∈S} γ_i) |S>`.

It implements the mode transformation

`U c_i U = γ_i c_i`,

so every bilinear is conjugated by `γ_i γ_j`. For nearest-neighbor bonds,
`γ_i γ_j = -1`; hence

`U H_F(v,w) U = -H_F(v,w)`.

Equivalently,

`H_F U = -U H_F`.

If `H_F ψ = E ψ`, then

`H_F (Uψ) = -E (Uψ)`,

so the many-body spectrum is symmetric about zero for every `M`.

For real `v,w`, the Fock Hamiltonian has real matrix entries. Complex
conjugation commutes with `H_F`, and

`C = U · conj`

is antiunitary with

`C(H_F ψ) = -H_F(Cψ)`.

This chapter does not diagonalize the Fock Hamiltonian and does not take a
thermodynamic limit.

## Definitions

:::definition
id: def-ssh-chain-fock-chiral
lean_target: LoomSciPhys/SSHChainChiral.lean
---
The unified Fock chiral involution is

`U |S> = (∏_{i∈S} (-1)^i) |S>`.

It is unitary and satisfies `U^2 = 1`.
:::

:::definition
id: def-ssh-chain-particle-hole
lean_target: LoomSciPhys/SSHChainChiral.lean
---
For a Fock state `ψ`, componentwise complex conjugation is

`(Kψ)(S) = overline{ψ(S)}`.

The unified particle-hole map is

`Cψ = U (Kψ)`.

For real hoppings, `C` is antiunitary and reverses the sign of the Fock
Hamiltonian.
:::

## Theorems

:::theorem
id: thm-ssh-chain-fock-chiral-square
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainChiral.lean
lean_target: LoomSciPhys/SSHChainChiral.lean
assumptions:
  - The chain has 2M+2 sites.
  - The chiral signs are (-1)^i.
dependencies:
  - def-ssh-chain-fock-chiral
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The unified Fock chiral operator is an involution:

`U^2 = 1`.
:::

:::theorem
id: thm-ssh-chain-fock-chiral-symmetry
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainChiral.lean
lean_target: LoomSciPhys/SSHChainChiral.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - U is the unified Fock chiral involution.
dependencies:
  - def-ssh-chain-fock-chiral
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** Chiral conjugation reverses the Fock Hamiltonian:

`U H_F(v,w) U = -H_F(v,w)`.
:::

:::theorem
id: thm-ssh-chain-fock-chiral-anticommute
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainChiral.lean
lean_target: LoomSciPhys/SSHChainChiral.lean
assumptions:
  - U is the unified Fock chiral involution.
  - U H_F U = -H_F and U^2 = 1.
dependencies:
  - thm-ssh-chain-fock-chiral-square
  - thm-ssh-chain-fock-chiral-symmetry
source_refs:
  - asboth-2016
---
**Statement.** The unified chiral operator anticommutes with `H_F`:

`H_F(v,w) U = -U H_F(v,w)`.
:::

:::theorem
id: thm-ssh-chain-fock-spectrum-symmetric
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainChiral.lean
lean_target: LoomSciPhys/SSHChainChiral.lean
assumptions:
  - U is the unified Fock chiral involution.
  - H_F anticommutes with U.
  - H_F ψ = E ψ.
dependencies:
  - thm-ssh-chain-fock-chiral-anticommute
source_refs:
  - asboth-2016
---
**Statement.** If `H_F ψ = E ψ`, then

`H_F (Uψ) = (-E)(Uψ)`.

Thus the many-body spectrum is symmetric about zero for every `M`.
:::

:::theorem
id: thm-ssh-chain-fock-particle-hole
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainChiral.lean
lean_target: LoomSciPhys/SSHChainChiral.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The hoppings v and w are real.
  - C is the antiunitary map U · conj.
dependencies:
  - def-ssh-chain-particle-hole
  - thm-ssh-chain-fock-chiral-anticommute
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For real hoppings and every Fock state `ψ`,

`C(H_F(v,w) ψ) = -H_F(v,w)(Cψ)`.
:::

## Proof sketches

**Chiral involution.** Each occupation-state eigenvalue is a product of `±1`
signs, so squaring gives `1`.

**Chiral symmetry.** For nearest-neighbor `i,j`, the signs `(-1)^i` and
`(-1)^j` are opposite, so their product is `-1`. Non-nearest-neighbor entries of
the chain Hamiltonian vanish. Summing the bilinears gives `U H_F U = -H_F`.

**Spectral pairing.** From `U H_F U = -H_F` and `U^2 = 1`, one gets
`H_F U = -U H_F`. Applying this to an eigenvector gives the energy partner.

**Particle-hole.** For real hoppings, the Fock matrix has real entries, so
complex conjugation commutes with it. Combining with the chiral
anticommutation gives the antiunitary relation.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainChiral.lean`. It defines the alternating
sign function, the unified Fock chiral operator, and the particle-hole map. It
proves the five statements above.

The chiral symmetry proof reduces to the entrywise identity
`γ_i γ_j H_ij = -H_ij` for the unified chain. The particle-hole proof uses the
generic realness lemma for `secondQuantized` and the generic complex-conjugation
action on Fock states.

## Exercises

:::exercise
id: ex-ssh-chain-chiral-01
difficulty: basic
---
What is the chiral sign of site `3`? What is the sign of site `4`?
:::

:::exercise
id: ex-ssh-chain-chiral-02
difficulty: basic
---
Why does `U^2 = 1` hold on every occupation state?
:::

:::exercise
id: ex-ssh-chain-chiral-03
difficulty: intermediate
---
Explain why nearest-neighbor chiral signs multiply to `-1`.
:::

:::exercise
id: ex-ssh-chain-chiral-04
difficulty: intermediate
---
Why does particle-hole symmetry use `U` followed by complex conjugation?
:::

## Answers

:::answer
for: ex-ssh-chain-chiral-01
---
The sign of site `3` is `-1`; the sign of site `4` is `+1`.
:::

:::answer
for: ex-ssh-chain-chiral-02
---
The eigenvalue is a product of signs `±1`. Squaring each factor gives `1`.
:::

:::answer
for: ex-ssh-chain-chiral-03
---
Nearest neighbors have opposite parity, so one sign is `+1` and the other is
`-1`.
:::

:::answer
for: ex-ssh-chain-chiral-04
---
`U` alone is unitary and gives chiral symmetry. Particle-hole symmetry is
antiunitary; for real hoppings it is obtained by composing `U` with complex
conjugation.
:::

## Common misconceptions

- **The chiral lift is not `∑ (-1)^i n_i`.** It is the product of signs over
  occupied modes.
- **Chiral symmetry is unitary; particle-hole symmetry is antiunitary.**
- **Spectral pairing is not a full many-body solution.**
- **The construction is finite-dimensional.** No thermodynamic limit is taken.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.
- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.

## Related nodes

This chapter extends the unified chain `cm-ssh-chain` with many-body chiral and
particle-hole symmetry, completing the symmetry layer for the even-length
finite-chain family.
