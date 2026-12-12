---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chiral
slug: ssh-chiral
mechanism_ref: mechanisms/cm-ssh-chiral.json
lang: en
title: SSH many-body chiral and particle-hole symmetry
subtitle: Fock-space involutions, spectral pairing, and antiunitary conjugation
part: 3
part_title: Many-body foundations
order: 9
reading_minutes: 17
prerequisites:
  - cm-ssh-many-body
  - cm-ssh-second-quantized
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-many-body
  - cm-ssh-second-quantized
---

## What this chapter asks

How does the single-particle chiral symmetry of the SSH chain lift to the
finite Fock space? What operator implements it? What happens to the spectrum?
And how does complex conjugation turn the unitary chiral symmetry into an
antiunitary particle-hole transformation?

This chapter constructs both operators explicitly and proves their algebraic
relations with the second-quantized SSH Hamiltonian.

## Learning objectives

After this chapter, a reader should be able to:

1. define the Fock-space chiral involution `U`;
2. explain why `U c_i U = Γ_ii c_i`;
3. state `U H_F U = -H_F`;
4. derive the spectral pairing `E ↔ -E`;
5. define the antiunitary particle-hole map `C = U · conj`;
6. state `C(H_F ψ) = -H_F(Cψ)` for real hoppings.

## Prerequisites

- the second-quantized SSH Hamiltonian from `cm-ssh-second-quantized`;
- particle-number conservation and Hermiticity from `cm-ssh-many-body`;
- the single-particle chiral operator `Γ = diag(1,-1,1,-1)`.

## Physical picture

The single-particle SSH chain has a chiral symmetry: conjugation by

`Γ = diag(1, -1, 1, -1)`

changes the sign of the Hamiltonian,

`Γ H Γ = -H`.

On the Fock space, the correct lift is not the diagonal operator
`∑ Γ_ii n_i`. It is the **involution**

`U |S> = (∏_{i∈S} Γ_ii) |S>`.

Its eigenvalue is `+1` or `-1`, depending on how many occupied modes lie on the
negative-parity sublattice. It implements the mode transformation

`U c_i U = Γ_ii c_i`,

and therefore sends every bilinear to

`c_i† c_j ↦ Γ_ii Γ_jj c_i† c_j`.

Since the SSH matrix only connects sites of opposite parity, every nonzero
hopping changes sign:

`U H_F(v,w) U = -H_F(v,w)`.

Equivalently,

`H_F U = -U H_F`.

Thus `U` anticommutes with the Hamiltonian. If `H_F ψ = E ψ`, then

`H_F (Uψ) = -E (Uψ)`,

so the many-body spectrum is symmetric about zero.

For real `v` and `w`, the Fock-space Hamiltonian also has real matrix entries.
Complex conjugation `K` therefore commutes with `H_F`. The composition

`C = U · K`

is antiunitary and satisfies

`C(H_F ψ) = -H_F(Cψ)`.

This is the particle-hole partner of the unitary chiral symmetry.

This chapter does not diagonalize the many-body Hamiltonian and does not
introduce interactions or a thermodynamic limit.

## Definitions

:::definition
id: def-ssh-fock-chiral-operator
lean_target: LoomSciPhys/SSHChiral.lean
---
The Fock-space chiral involution is the diagonal operator

`U |S> = (∏_{i∈S} Γ_ii) |S>`,

where `Γ = diag(1,-1,1,-1)`. Equivalently,

`U = ∏_{i: Γ_ii = -1} (-1)^{n_i}`.

It is unitary and satisfies `U^2 = 1`.
:::

:::definition
id: def-ssh-fock-particle-hole
lean_target: LoomSciPhys/SSHParticleHole.lean
---
For a Fock state `ψ`, componentwise complex conjugation is

`(Kψ)(S) = overline{ψ(S)}`.

The particle-hole map is

`Cψ = U (Kψ)`.

For real hoppings, `C` is antiunitary and reverses the sign of the
second-quantized Hamiltonian.
:::

## Theorems

:::theorem
id: thm-ssh-fock-chiral-square
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChiral.lean
lean_target: LoomSciPhys/SSHChiral.lean
assumptions:
  - The Fock space has four modes.
  - The chiral signs are the diagonal entries of diag(1,-1,1,-1).
dependencies:
  - def-ssh-fock-chiral-operator
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The many-body chiral operator is an involution:

`U^2 = 1`.
:::

:::theorem
id: thm-ssh-fock-chiral-symmetry
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChiral.lean
lean_target: LoomSciPhys/SSHChiral.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The Fock-space chiral operator is U.
  - H_F is the second-quantized SSH Hamiltonian.
dependencies:
  - def-ssh-fock-chiral-operator
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** Conjugation by `U` changes the sign of the second-quantized SSH
Hamiltonian:

`U H_F(v,w) U = -H_F(v,w)`.
:::

:::theorem
id: thm-ssh-fock-chiral-anticommute
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChiral.lean
lean_target: LoomSciPhys/SSHChiral.lean
assumptions:
  - U is the Fock-space chiral involution.
  - U H_F U = -H_F and U^2 = 1.
dependencies:
  - thm-ssh-fock-chiral-square
  - thm-ssh-fock-chiral-symmetry
source_refs:
  - asboth-2016
---
**Statement.** The chiral operator anticommutes with the Hamiltonian:

`H_F(v,w) U = -U H_F(v,w)`.
:::

:::theorem
id: thm-ssh-fock-spectrum-symmetric
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChiral.lean
lean_target: LoomSciPhys/SSHChiral.lean
assumptions:
  - U is the Fock-space chiral involution.
  - H_F anticommutes with U.
  - H_F ψ = E ψ.
dependencies:
  - thm-ssh-fock-chiral-anticommute
source_refs:
  - asboth-2016
---
**Statement.** If `H_F ψ = E ψ`, then

`H_F (Uψ) = (-E)(Uψ)`.

Thus the many-body spectrum is symmetric about zero.
:::

:::theorem
id: thm-ssh-fock-particle-hole
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHParticleHole.lean
lean_target: LoomSciPhys/SSHParticleHole.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The hoppings v and w are real.
  - C is the antiunitary particle-hole map U · conj.
dependencies:
  - def-ssh-fock-particle-hole
  - thm-ssh-fock-chiral-anticommute
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For real hoppings and every Fock state `ψ`,

`C(H_F(v,w) ψ) = -H_F(v,w) (Cψ)`.
:::

## Proof sketches

**The chiral involution.** On an occupation state `|S>`, the eigenvalue is
`∏_{i∈S} Γ_ii`, which is `±1`. Squaring gives `1`.

**Bilinear conjugation.** If `i ∉ S`, then

`χ(insert i S) = Γ_ii χ(S)`.

If `i ∈ S`, then

`χ(S \ {i}) = Γ_ii χ(S)`,

because `Γ_ii^2 = 1`. Hence `U c_i U = Γ_ii c_i`. Applying this to both
operators in `c_i† c_j` gives the factor `Γ_ii Γ_jj`.

**Chiral symmetry.** For SSH, every nonzero matrix element `H_ij` connects
opposite parities, so `Γ_ii Γ_jj = -1`. Summing the bilinears gives
`U H_F U = -H_F`.

**Spectral pairing.** From `U H_F U = -H_F` and `U^2 = 1`, one gets
`H_F U = -U H_F`. Applying this to an eigenvector gives the energy partner.

**Particle-hole.** For real hoppings, `H_F` has real entries, so complex
conjugation commutes with matrix-vector multiplication. Combining this with
`H_F U = -U H_F` gives the antiunitary relation.

## Formalization notes

The generic chiral conjugation lives in
`LoomSciPhys/ChiralSymmetry.lean`:

- `chiralSign`, `fockChiral`;
- `fockChiral_bilinear`;
- `fockChiral_secondQuantized`.

The SSH chiral instance is `LoomSciPhys/SSHChiral.lean`:

- `sshFockChiral`;
- `ssh_fock_chiral_square`;
- `ssh_fock_chiral_symmetry`;
- `ssh_fock_chiral_anticommute`;
- `ssh_fock_spectrum_symmetric`.

The particle-hole layer is `LoomSciPhys/SSHParticleHole.lean`:

- realness of the Fock-space SSH matrix for real hoppings;
- `conjState` and `conjState_mulVec_of_real`;
- `sshParticleHole`;
- `ssh_fock_particle_hole`.

The antiunitary map is formalized as a function on Fock states, not as a
matrix. Its antiunitarity is expressed by the explicit complex-conjugation
operation and the relation `C(Hψ) = -H(Cψ)`.

## Exercises

:::exercise
id: ex-ssh-chiral-01
difficulty: basic
---
Compute the chiral eigenvalue of `|{1}>` and `|{0,2}>`.
:::

:::exercise
id: ex-ssh-chiral-02
difficulty: basic
---
Why does `U^2 = 1` hold on every occupation state?
:::

:::exercise
id: ex-ssh-chiral-03
difficulty: intermediate
---
Show that `U c_i U = Γ_ii c_i` on `|S>` for both `i ∈ S` and `i ∉ S`.
:::

:::exercise
id: ex-ssh-chiral-04
difficulty: intermediate
---
Explain why particle-hole conjugation uses `U` followed by complex
conjugation, rather than `U` alone.
:::

## Answers

:::answer
for: ex-ssh-chiral-01
---
`Γ_11 = -1`, so `|{1}>` has eigenvalue `-1`. `Γ_00 Γ_22 = 1`, so `|{0,2}>`
has eigenvalue `+1`.
:::

:::answer
for: ex-ssh-chiral-02
---
The eigenvalue is a product of signs `±1`. Squaring every factor gives `1`,
and the product of `1`s is `1`.
:::

:::answer
for: ex-ssh-chiral-03
---
If `i ∉ S`, creating `i` multiplies the chiral product by `Γ_ii`. If
`i ∈ S`, removing `i` also multiplies by `Γ_ii`, since `Γ_ii^2 = 1`.
:::

:::answer
for: ex-ssh-chiral-04
---
`U` alone is unitary and implements chiral symmetry. Particle-hole symmetry
is antiunitary; it reverses the sign of the Hamiltonian and conjugates complex
coefficients. For real hoppings, combining `U` with complex conjugation gives
that antiunitary map.
:::

## Common misconceptions

- **The chiral lift is not `∑ Γ_ii n_i`.** The correct Fock-space operator is
  the product of signs over occupied modes.
- **Chiral symmetry is unitary; particle-hole symmetry is antiunitary.** They
  are related by complex conjugation for real hoppings.
- **Spectral pairing is not a full many-body solution.** It pairs energies but
  does not diagonalize the Hamiltonian.
- **The construction is finite-dimensional.** No thermodynamic limit or
  interacting terms are included.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter extends `cm-ssh-many-body` with the many-body chiral and
particle-hole structures. It closes the non-interacting SSH symmetry layer at
the finite Fock-space level. The next step is the many-body spectrum or an
interacting/longer-chain extension.
