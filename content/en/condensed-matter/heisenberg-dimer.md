---
schema: loomsci.formal.chapter.v1
chapter_id: cm-heisenberg-dimer
slug: heisenberg-dimer
mechanism_ref: mechanisms/cm-heisenberg-dimer.json
lang: en
title: Heisenberg dimer
subtitle: Exchange coupling, singlet/triplet splitting, and the two-spin spectrum
part: 1
part_title: Spin and magnetism
order: 2
reading_minutes: 16
prerequisites:
  - cm-spin
translation_status: source
updated_at: 2026-12-10
node_refs: []
---

## What this chapter asks

What happens when two spin-1/2 objects are coupled by an exchange interaction?
Why does the four-dimensional product space split into one singlet and three
triplet states? And what is the energy gap between them?

This chapter is the first composition step: it takes the two-spin sector and
the singlet/triplet basis from `cm-spin` and adds a Heisenberg exchange term.

## Learning objectives

After this chapter, a reader should be able to:

1. write the Heisenberg dimer Hamiltonian `H = J S_1 dot S_2`;
2. derive the singlet and triplet energies from `S^2`;
3. identify the singlet as the ground state for antiferromagnetic `J > 0`;
4. state the singlet-triplet gap;
5. explain why the dimer is a minimal exchange-coupled model.

## Prerequisites

- the two-spin product basis from `cm-spin`;
- the singlet and triplet vectors from `cm-spin`;
- the identity `S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2`;
- `hbar = 1`.

## Physical picture

Two localized spin-1/2 moments can lower their energy by anti-aligning when the
exchange coupling is antiferromagnetic. The singlet is rotationally invariant;
the triplet carries total spin one and is threefold degenerate in the absence
of anisotropy or a magnetic field.

The model is deliberately minimal. It keeps only the isotropic exchange term.
Anisotropy, dipole interactions, disorder, and coupling to a bath are separate
extensions.

## Definitions

:::definition
id: def-exchange-dot
lean_target: LoomSciPhys/HeisenbergDimer.lean
---
The exchange dot product is

`S_1 dot S_2 = S_1x S_2x + S_1y S_2y + S_1z S_2z`.

With `hbar = 1`, the two-spin operators are the matrices from `cm-spin` in the
ordered basis

`|up up>`, `|up down>`, `|down up>`, `|down down>`.
:::

:::definition
id: def-heisenberg-dimer-hamiltonian
lean_target: LoomSciPhys/HeisenbergDimer.lean
---
The isotropic Heisenberg dimer Hamiltonian is

`H = J S_1 dot S_2`,

where `J` is the exchange constant. Positive `J` is antiferromagnetic;
negative `J` is ferromagnetic.
:::

:::definition
id: def-dimer-spectrum
lean_target: LoomSciPhys/HeisenbergDimer.lean
---
The dimer spectrum is the pair of energies

`E_s = -3J/4` on the singlet,

`E_t = +J/4` on each triplet state.

The singlet-triplet gap is `E_t - E_s = J`.
:::

## Theorems

:::theorem
id: thm-dimer-singlet-energy
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/HeisenbergDimer.lean
lean_target: LoomSciPhys/HeisenbergDimer.lean
assumptions:
  - Two spin-1/2 objects with the product basis from cm-spin.
  - S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2.
  - S_1^2 = S_2^2 = (3/4) I.
dependencies:
  - def-exchange-dot
  - def-heisenberg-dimer-hamiltonian
source_refs:
  - auerbach-1994
  - sakurai-2020
---
**Statement.** The singlet `|0,0>` is an eigenstate of `H = J S_1 dot S_2`
with eigenvalue `-3J/4`.
:::

:::theorem
id: thm-dimer-triplet-energy
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/HeisenbergDimer.lean
lean_target: LoomSciPhys/HeisenbergDimer.lean
assumptions:
  - Two spin-1/2 objects with the product basis from cm-spin.
  - S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2.
  - S_1^2 = S_2^2 = (3/4) I.
dependencies:
  - def-exchange-dot
  - def-heisenberg-dimer-hamiltonian
source_refs:
  - auerbach-1994
  - sakurai-2020
---
**Statement.** Each triplet state `|1,+1>`, `|1,0>`, `|1,-1>` is an
eigenstate of `H = J S_1 dot S_2` with eigenvalue `J/4`.
:::

:::theorem
id: thm-dimer-gap
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/HeisenbergDimer.lean
lean_target: LoomSciPhys/HeisenbergDimer.lean
assumptions:
  - The singlet energy is -3J/4 and the triplet energy is J/4.
dependencies:
  - thm-dimer-singlet-energy
  - thm-dimer-triplet-energy
source_refs:
  - auerbach-1994
---
**Statement.** The singlet-triplet energy gap is `J`.
:::

## Proof sketches

**Singlet and triplet energies.** Use

`S_1 dot S_2 = (S^2 - S_1^2 - S_2^2) / 2`.

For two spin-1/2 objects, `S_1^2 = S_2^2 = (3/4) I`. The singlet has
`S^2 = 0`, so

`S_1 dot S_2 = (0 - 3/4 - 3/4) / 2 = -3/4`.

Each triplet has `S^2 = 2`, so

`S_1 dot S_2 = (2 - 3/4 - 3/4) / 2 = 1/4`.

Multiplying by `J` gives the stated energies.

**Gap.** Subtracting the singlet energy from the triplet energy gives
`J/4 - (-3J/4) = J`.

## Formalization notes

The Lean target is `LoomSciPhys/HeisenbergDimer.lean`. It imports
`LoomSciPhys/Spin.lean`, defines `twoSpinDot` and `dimerHamiltonian`, and
checks the singlet, triplet, and gap statements by matrix computation over
`Complex`.

The formal statement uses a complex exchange constant `J`. The sign
interpretation `J > 0` antiferromagnetic is a physical convention, not part of
the matrix algebra.

## Exercises

:::exercise
id: ex-dimer-01
difficulty: basic
---
Starting from `S^2 = S_1^2 + S_2^2 + 2 S_1 dot S_2`, derive the singlet
energy.
:::

:::exercise
id: ex-dimer-02
difficulty: basic
---
Evaluate `S_1 dot S_2` on a triplet state and explain why all three triplet
states have the same energy in the isotropic model.
:::

:::exercise
id: ex-dimer-03
difficulty: medium
---
For `J > 0`, identify the ground state. What changes when `J < 0`?
:::

## Answers

:::answer
for: ex-dimer-01
---
On the singlet `S^2 = 0` and `S_1^2 = S_2^2 = 3/4`. Therefore
`S_1 dot S_2 = (0 - 3/2)/2 = -3/4`, and `H = J S_1 dot S_2` has energy
`-3J/4`.
:::

:::answer
for: ex-dimer-02
---
On every triplet, `S^2 = 2`, so
`S_1 dot S_2 = (2 - 3/2)/2 = 1/4`. Isotropic exchange depends only on total
spin, so the three triplet states are degenerate.
:::

:::answer
for: ex-dimer-03
---
For `J > 0`, the singlet has the lower energy and is the ground state. For
`J < 0`, the triplet lies lower and becomes the ground-state multiplet.
:::

## Common misconceptions

- **The gap is not `3J/4`.** The energies are `-3J/4` and `J/4`; the
  difference is `J`.
- **The triplet is not one state.** It is a three-dimensional multiplet in the
  isotropic model.
- **The dimer is not a thermodynamic phase.** It is a two-spin model; chains
  and lattices require additional structure.
- **A Lean proof is not an experimental confirmation.** It verifies the
  matrix model, not a material.

## References

- `auerbach-1994` — A. Auerbach, *Interacting Electrons and Quantum
  Magnetism*, Springer, 1994, Ch. 2.
- `sakurai-2020` — J. J. Sakurai and J. Napolitano, *Modern Quantum
  Mechanics*, 3rd ed., Cambridge University Press, 2020, Ch. 3.

## Related nodes

This chapter composes after `cm-spin`. The composition edge is recorded in
the `cm-spin` mechanism card and uses the two-spin state space and the
singlet/triplet basis as its interface.
