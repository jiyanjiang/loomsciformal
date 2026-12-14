---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-spectrum
slug: ssh-spectrum
mechanism_ref: mechanisms/cm-ssh-spectrum.json
lang: en
title: SSH many-body spectrum structure
subtitle: Particle-number sectors, sector dimensions, and elementary zero modes
part: 3
part_title: Many-body foundations
order: 10
reading_minutes: 15
prerequisites:
  - cm-ssh-many-body
  - cm-ssh-chiral
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-many-body
  - cm-ssh-chiral
---

## What this chapter asks

How does the 16-dimensional SSH Fock space split into particle-number sectors?
What are the dimensions of those sectors? Which many-body states are exact
zero modes without diagonalizing the Hamiltonian?

This chapter proves the block decomposition by particle number and identifies
the vacuum and fully occupied states as exact zero modes. It also proves the
sector dimensions `1, 4, 6, 4, 1`.

## Learning objectives

After this chapter, a reader should be able to:

1. define the `k`-particle sector of the four-mode Fock space;
2. explain why `H_F` preserves each number sector;
3. state the sector dimensions;
4. prove that the vacuum is a zero mode;
5. prove that the fully occupied state is a zero mode.

## Prerequisites

- the second-quantized SSH Hamiltonian from `cm-ssh-second-quantized`;
- particle-number conservation from `cm-ssh-many-body`;
- the chiral/particle-hole layer from `cm-ssh-chiral`.

## Physical picture

The four-mode Fock space has 16 states. The total number operator is diagonal:

`\hat N |S> = |S| |S>`.

Since `H_F` commutes with `\hat N`, it cannot mix states with different occupation
numbers. Therefore the 16-dimensional matrix is block diagonal with blocks

`1, 4, 6, 4, 1`

for particle numbers `0,1,2,3,4`.

The vacuum `|∅>` is annihilated by every term `c_i† c_j`, because every
annihilator kills the empty state. Thus the vacuum is always a zero mode.

The fully occupied state `|full>` is also a zero mode for SSH, because the
single-particle SSH matrix has zero diagonal. Creating a particle is impossible
when all modes are occupied, and the only surviving term would be
`h_ii c_i† c_i`, whose coefficient is zero. Hence

`H_F |full> = 0`.

This chapter does not compute the full spectra of the four blocks. It gives the
block decomposition, the sector dimensions, and two exact zero modes.

## Definitions

:::definition
id: def-ssh-fock-number-sector
lean_target: LoomSciPhys/SSHSpectrum.lean
---
For `k ∈ C`, define the `k`-particle sector as the eigenspace

`{ψ : \hat N ψ = k ψ}`

of the total number operator on the four-mode Fock space.
:::

:::definition
id: def-ssh-fock-vacuum-full
lean_target: LoomSciPhys/SSHSpectrum.lean
---
The vacuum is

`|∅>`

and the fully occupied state is

`|full> = |{0,1,2,3}>`.

They are the `0`-particle and `4`-particle basis states.
:::

## Theorems

:::theorem
id: thm-ssh-fock-number-sector
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSpectrum.lean
lean_target: LoomSciPhys/SSHSpectrum.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - \hat N is the total occupation number operator.
  - \hat N ψ = k ψ.
dependencies:
  - def-ssh-fock-number-sector
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The second-quantized SSH Hamiltonian preserves every number
sector:

`\hat N ψ = k ψ  →  \hat N (H_F ψ) = k (H_F ψ)`.
:::

:::theorem
id: thm-ssh-fock-vacuum-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSpectrum.lean
lean_target: LoomSciPhys/SSHSpectrum.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The vacuum is the empty occupation state.
dependencies:
  - def-ssh-fock-vacuum-full
source_refs:
  - su-schrieffer-heeger-1979
---
**Statement.** The Fock vacuum is an exact zero mode:

`H_F(v,w) |∅> = 0`.
:::

:::theorem
id: thm-ssh-fock-full-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSpectrum.lean
lean_target: LoomSciPhys/SSHSpectrum.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The single-particle SSH matrix has zero diagonal.
dependencies:
  - def-ssh-fock-vacuum-full
source_refs:
  - su-schrieffer-heeger-1979
---
**Statement.** The fully occupied Fock state is an exact zero mode:

`H_F(v,w) |full> = 0`.
:::

:::theorem
id: thm-ssh-fock-sector-dimensions
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHSpectrum.lean
lean_target: LoomSciPhys/SSHSpectrum.lean
assumptions:
  - The Fock space has four modes.
  - The k-particle sector is indexed by Finset (Fin 4) with cardinality k.
dependencies:
  - def-ssh-fock-number-sector
source_refs:
  - negele-ormsby-1988
---
**Statement.** The dimension of the `k`-particle sector is

`dim F_4^(k) = Nat.choose 4 k`.

In particular, the dimensions are `1, 4, 6, 4, 1` for
`k = 0, 1, 2, 3, 4`.
:::

## Proof sketches

**Number sectors.** Since `\hat N H_F = H_F \hat N`, applying both sides to an
eigenvector `ψ` of `\hat N` with eigenvalue `k` gives

`\hat N(H_F ψ) = H_F(\hat Nψ) = k(H_F ψ)`.

Thus `H_F ψ` remains in the same eigenspace.

**Vacuum.** Every term in `H_F` contains an annihilation operator. All
annihilation operators kill `|∅>`, so every term vanishes.

**Full state.** On `|full>`, a term `c_i† c_j` vanishes when `i ≠ j`, because
removing `j` still leaves `i` occupied and creation is blocked. When `i = j`,
the term is `h_ii c_i† c_i`, and `h_ii = 0` for SSH. Hence the whole sum
vanishes.

**Sector dimensions.** Choosing `k` occupied modes out of four gives
`Nat.choose 4 k`. The standard finite-set count proves this.

## Formalization notes

The Lean file is `LoomSciPhys/SSHSpectrum.lean`. It contains:

- `secondQuantized_preserves_number_sector` and the SSH wrapper;
- `secondQuantized_vacuum` and `ssh_fock_vacuum_zero`;
- `secondQuantized_full` and `ssh_fock_full_zero`;
- `ssh_fock_sector_dimensions`.

The block decomposition is expressed through the total number operator, not by
constructing explicit block matrices. The zero-mode statements are exact
finite-dimensional identities.

## Exercises

:::exercise
id: ex-ssh-spectrum-01
difficulty: basic
---
List the dimensions of the five particle-number sectors of the four-mode Fock
space.
:::

:::exercise
id: ex-ssh-spectrum-02
difficulty: basic
---
Why is the vacuum a zero mode for every non-interacting hopping Hamiltonian?
:::

:::exercise
id: ex-ssh-spectrum-03
difficulty: intermediate
---
Explain why `c_i† c_j |full> = 0` for `i ≠ j`.
:::

:::exercise
id: ex-ssh-spectrum-04
difficulty: intermediate
---
Why does the zero diagonal of the SSH matrix imply `H_F |full> = 0`?
:::

## Answers

:::answer
for: ex-ssh-spectrum-01
---
The dimensions are `1, 4, 6, 4, 1` for particle numbers `0,1,2,3,4`.
:::

:::answer
for: ex-ssh-spectrum-02
---
Every term contains an annihilation operator, and every annihilation operator
kills the empty occupation state.
:::

:::answer
for: ex-ssh-spectrum-03
---
Removing `j` leaves `i` occupied because `i ≠ j`. Creating `i` in an already
occupied mode is forbidden by Fermi statistics.
:::

:::answer
for: ex-ssh-spectrum-04
---
Only the `i = j` terms can survive on the full state, contributing `h_ii`.
Since every diagonal entry of the SSH matrix is zero, the full sum is zero.
:::

## Common misconceptions

- **The Fock-space blocks are not all the same size.** They have dimensions
  `1,4,6,4,1`.
- **The vacuum is not the only zero mode.** The full state is also a zero mode
  for SSH.
- **Zero modes do not imply a nontrivial topological phase.** This is a finite
  spectral statement.
- **Block decomposition is not full diagonalization.** The four blocks still
  require their own spectra.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.
- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.

## Related nodes

This chapter extends `cm-ssh-many-body` and `cm-ssh-chiral` with the
particle-number block structure and elementary zero modes. The next step is the
spectrum of the four blocks or a longer finite chain.
