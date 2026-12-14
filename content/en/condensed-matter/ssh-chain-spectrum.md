---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-chain-spectrum
slug: ssh-chain-spectrum
mechanism_ref: mechanisms/cm-ssh-chain-spectrum.json
lang: en
title: Unified block spectrum and zero-mode counting
subtitle: Number sectors, vacuum/full modes, and the edge zero subspace at v = 0
part: 3
part_title: Many-body foundations
order: 14
reading_minutes: 17
prerequisites:
  - cm-ssh-chain
  - cm-ssh-chain-chiral
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-chain
  - cm-ssh-chain-chiral
---

## What this chapter asks

How does the unified `2M+2`-site SSH Fock Hamiltonian split into
particle-number blocks? What are the block dimensions? Which states are exact
zero modes for every `M`? At `v = 0`, how large is the edge zero-mode subspace?

This chapter proves the block persistence, identifies the vacuum and fully
occupied zero modes, and shows that every Fock state supported only on the two
edge sites is annihilated at `v = 0`.

## Learning objectives

After this chapter, a reader should be able to:

1. define the `k`-particle sector of the unified chain;
2. explain why `H_F` preserves every number sector;
3. state the block dimensions `Nat.choose (2M+2) k`;
4. identify the vacuum and full-state zero modes;
5. define the edge-supported subspace at `v = 0`;
6. list its four basis zero modes.

## Prerequisites

- the unified chain from `cm-ssh-chain`;
- the chiral/particle-hole layer from `cm-ssh-chain-chiral`;
- the number-sector construction from `cm-ssh-spectrum`.

## Physical picture

The total number operator is diagonal in the occupation basis. Since it
commutes with `H_F`, the Fock Hamiltonian is block diagonal by particle number.
The `k`-particle block has dimension

`dim F_(2M+2)^(k) = Nat.choose (2M+2) k`.

The vacuum `|∅>` and the fully occupied state `|full>` are exact zero modes.
The vacuum is killed by every annihilation operator; the full state survives
only through diagonal bilinears, whose coefficients vanish for the SSH matrix.

At `v = 0`, the two edge sites are decoupled from the rest of the chain.
Every Fock state supported only on the edge sites is therefore annihilated.
In particular, the four basis states

`|∅>`, `|{0}>`, `|{2M+1}>`, `|{0,2M+1}>`

are exact zero modes.

This chapter does not compute the full spectra of the number blocks. It gives
the block decomposition and a lower bound on the zero-mode structure.

## Definitions

:::definition
id: def-ssh-chain-number-sector
lean_target: LoomSciPhys/SSHChainSpectrum.lean
---
For `k ∈ C`, the `k`-particle sector is the eigenspace

`{ψ : \hat N ψ = k ψ}`

of the total number operator on the `2M+2`-mode Fock space.
:::

:::definition
id: def-ssh-chain-edge-subspace
lean_target: LoomSciPhys/SSHChainSpectrum.lean
---
The edge-supported subspace is spanned by occupation states `S` satisfying

`S ⊆ {0, 2M+1}`.

It has four basis states: `|∅>`, `|{0}>`, `|{2M+1}>`, `|{0,2M+1}>`.
:::

## Theorems

:::theorem
id: thm-ssh-chain-fock-number-sector
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainSpectrum.lean
lean_target: LoomSciPhys/SSHChainSpectrum.lean
assumptions:
  - The unified chain has 2M+2 sites.
  - \hat N is the total occupation number operator.
  - \hat N ψ = k ψ.
dependencies:
  - def-ssh-chain-number-sector
source_refs:
  - negele-ormsby-1988
---
**Statement.** The unified Fock Hamiltonian preserves every number sector:

`\hat N ψ = k ψ  →  \hat N (H_F ψ) = k (H_F ψ)`.
:::

:::theorem
id: thm-ssh-chain-fock-vacuum-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainSpectrum.lean
lean_target: LoomSciPhys/SSHChainSpectrum.lean
assumptions:
  - The unified chain has 2M+2 sites.
  - The vacuum is the empty occupation state.
dependencies:
  - def-ssh-chain-number-sector
source_refs:
  - su-schrieffer-heeger-1979
---
**Statement.** The vacuum is an exact zero mode:

`H_F(v,w) |∅> = 0`.
:::

:::theorem
id: thm-ssh-chain-fock-full-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainSpectrum.lean
lean_target: LoomSciPhys/SSHChainSpectrum.lean
assumptions:
  - The unified chain has 2M+2 sites.
  - The single-particle SSH matrix has zero diagonal.
dependencies:
  - def-ssh-chain-number-sector
source_refs:
  - su-schrieffer-heeger-1979
---
**Statement.** The fully occupied state is an exact zero mode:

`H_F(v,w) |full> = 0`.
:::

:::theorem
id: thm-ssh-chain-fock-edge-subspace-zero
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainSpectrum.lean
lean_target: LoomSciPhys/SSHChainSpectrum.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
  - S is supported only on the edge sites.
dependencies:
  - def-ssh-chain-edge-subspace
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, every occupation basis state supported only on
`{0, 2M+1}` is annihilated:

`S ⊆ {0,2M+1}  →  H_F(0,w) |S> = 0`.
:::

:::theorem
id: thm-ssh-chain-fock-edge-zero-modes
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHChainSpectrum.lean
lean_target: LoomSciPhys/SSHChainSpectrum.lean
assumptions:
  - The chain has 2M+2 sites with open boundary conditions.
  - The outer hopping v is zero.
dependencies:
  - thm-ssh-chain-fock-edge-subspace-zero
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The four edge-supported basis states are exact zero modes:

`H_F(0,w) |∅> = 0`, `H_F(0,w) |{0}> = 0`,

`H_F(0,w) |{2M+1}> = 0`, `H_F(0,w) |{0,2M+1}> = 0`.
:::

## Proof sketches

**Number sectors.** From `\hat N H_F = H_F \hat N`, applying both sides to an eigenvector
of `\hat N` with eigenvalue `k` gives `\hat N(H_F ψ) = k(H_F ψ)`.

**Vacuum.** Every term contains an annihilation operator, and every
annihilation operator kills `|∅>`.

**Full state.** On `|full>`, a term `c_i† c_j` vanishes when `i ≠ j`, because
removing `j` leaves `i` occupied. When `i = j`, the coefficient `H_ii` is zero.

**Edge subspace.** At `v = 0`, the only nonzero hoppings are between non-edge
sites. For an edge-supported state, any annihilation operator at a non-edge
site kills the state; any edge-site annihilation has zero coefficient. Hence
the whole Hamiltonian vanishes on the edge subspace.

**Four zero modes.** Apply the edge-subspace theorem to the four subsets of
`{0, 2M+1}`.

## Formalization notes

The Lean file is `LoomSciPhys/SSHChainSpectrum.lean`. It proves number-sector
preservation, vacuum and full-state zero modes, the edge-subspace vanishing
theorem, and the four edge zero modes.

The block dimensions are provided by
`LoomSciPhys.sshChain_fock_sector_dimensions` in `cm-ssh-chain`. This chapter
does not re-prove them; it uses the same number-sector framework.

## Exercises

:::exercise
id: ex-ssh-chain-spectrum-01
difficulty: basic
---
List the five particle-number sectors of the four-site chain and their
dimensions.
:::

:::exercise
id: ex-ssh-chain-spectrum-02
difficulty: basic
---
Why is the full state a zero mode for the SSH chain?
:::

:::exercise
id: ex-ssh-chain-spectrum-03
difficulty: intermediate
---
At `v = 0`, why is every state supported only on the edge sites annihilated?
:::

:::exercise
id: ex-ssh-chain-spectrum-04
difficulty: intermediate
---
How many edge-supported basis zero modes are there for any `M`?
:::

## Answers

:::answer
for: ex-ssh-chain-spectrum-01
---
For four sites the dimensions are `1,4,6,4,1`.
:::

:::answer
for: ex-ssh-chain-spectrum-02
---
On the full state, only diagonal bilinears can survive, and the SSH matrix has
zero diagonal.
:::

:::answer
for: ex-ssh-chain-spectrum-03
---
At `v = 0`, the edge sites have no nonzero hopping to the rest of the chain.
Any term involving a non-edge annihilation removes a particle that is not
present, and edge-site terms have zero coefficient.
:::

:::answer
for: ex-ssh-chain-spectrum-04
---
There are four: `|∅>`, `|{0}>`, `|{2M+1}>`, and `|{0,2M+1}>`.
:::

## Common misconceptions

- **Block preservation is not full diagonalization.** Each number block still
  has its own spectrum.
- **The edge subspace is only four-dimensional.** It gives four zero modes,
  not the whole zero-mode space.
- **The full-state zero mode is not an edge mode.** It involves all sites.
- **No thermodynamic limit is taken.** `M` is finite.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.
- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.

## Related nodes

This chapter extends `cm-ssh-chain` and `cm-ssh-chain-chiral` with the
number-block structure and the edge zero subspace. The next step is the
spectrum inside the number blocks or an interacting extension.
