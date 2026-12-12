---
schema: loomsci.formal.chapter.v1
chapter_id: cm-fock-car
slug: fock-car
mechanism_ref: mechanisms/cm-fock-car.json
lang: en
title: Two-mode Fock space and CAR
subtitle: Finite occupation basis, creation/annihilation operators, and canonical anticommutation
part: 3
part_title: Many-body foundations
order: 5
reading_minutes: 14
prerequisites:
  - cm-spin
  - cm-ssh
translation_status: source
updated_at: 2026-12-12
node_refs: []
---

## What this chapter asks

What is the smallest Fock space for fermions? How are creation and annihilation
operators represented on an occupation basis? And what exactly are the
canonical anticommutation relations?

This chapter builds a two-mode finite-dimensional infrastructure layer. It is
the first step toward second quantization of the SSH chain.

## Learning objectives

After this chapter, a reader should be able to:

1. write the two-mode occupation basis;
2. write creation and annihilation matrices;
3. state the three CAR families;
4. verify that the vacuum is annihilated;
5. read the number operators from the occupation basis.

## Prerequisites

- finite-dimensional complex matrices;
- matrix-vector multiplication;
- the idea of an occupation number;
- no prior Fock-space formalism is assumed.

## Physical picture

For spinless fermions, each mode can be empty or occupied. With two modes there
are four states:

`|00>, |10>, |01>, |11>`.

Creation adds a particle with the correct fermionic sign; annihilation removes
one. The sign is essential: swapping two fermions changes the state by `-1`.
The canonical anticommutation relations encode this sign rule algebraically.

The model is deliberately finite. It does not introduce a thermodynamic limit,
a continuum field, or a CAR C*-algebra.

## Definitions

:::definition
id: def-fock-state-space
lean_target: LoomSciPhys/FockCAR.lean
---
The two-mode Fock space is

`F_2 = C^4`,

with occupation basis ordered as

`|00>, |10>, |01>, |11>`.

Here the first entry is mode 0 and the second is mode 1. The state is a
single-particle Fock state, not a spin chain.
:::

:::definition
id: def-creation-annihilation
lean_target: LoomSciPhys/FockCAR.lean
---
The annihilation operators `a_0`, `a_1` and creation operators
`a_0^dagger`, `a_1^dagger` act on the occupation basis by the usual
fermionic sign rule.

For mode 1, creating or annihilating when mode 0 is occupied contributes a
minus sign. This is the finite-dimensional origin of the CAR.
:::

:::definition
id: def-fock-vacuum-number
lean_target: LoomSciPhys/FockCAR.lean
---
The Fock vacuum is `|00>`. The number operators are

`n_0 = a_0^dagger a_0`, `n_1 = a_1^dagger a_1`.

In the occupation basis they are diagonal with eigenvalues `0` or `1`.
:::

## Theorems

:::theorem
id: thm-fock-car-creation-annihilation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockCAR.lean
lean_target: LoomSciPhys/FockCAR.lean
assumptions:
  - The Fock space has two modes and basis |00>, |10>, |01>, |11>.
  - Creation and annihilation matrices use the fermionic sign convention.
dependencies:
  - def-fock-state-space
  - def-creation-annihilation
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** The creation–annihilation anticommutators hold:

`{a_0, a_0^dagger} = 1`, `{a_1, a_1^dagger} = 1`,

`{a_0, a_1^dagger} = 0`, `{a_1, a_0^dagger} = 0`.
:::

:::theorem
id: thm-fock-car-creation-creation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockCAR.lean
lean_target: LoomSciPhys/FockCAR.lean
assumptions:
  - The Fock space has two modes and the standard occupation basis.
  - Creation operators use the fermionic sign convention.
dependencies:
  - def-fock-state-space
  - def-creation-annihilation
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** Creation operators anticommute:

`{a_0^dagger, a_1^dagger} = 0`,

and `{a_i^dagger, a_i^dagger} = 0` for each mode.
:::

:::theorem
id: thm-fock-car-annihilation-annihilation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockCAR.lean
lean_target: LoomSciPhys/FockCAR.lean
assumptions:
  - The Fock space has two modes and the standard occupation basis.
  - Annihilation operators use the fermionic sign convention.
dependencies:
  - def-fock-state-space
  - def-creation-annihilation
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** Annihilation operators anticommute:

`{a_0, a_1} = 0`,

and `{a_i, a_i} = 0` for each mode.
:::

:::theorem
id: thm-fock-vacuum
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockCAR.lean
lean_target: LoomSciPhys/FockCAR.lean
assumptions:
  - The Fock vacuum is |00>.
  - Annihilation operators use the fermionic sign convention.
dependencies:
  - def-fock-vacuum-number
source_refs:
  - negele-ormsby-1988
---
**Statement.** Both annihilation operators annihilate the vacuum:

`a_0 |00> = 0`, `a_1 |00> = 0`.
:::

:::theorem
id: thm-fock-number
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockCAR.lean
lean_target: LoomSciPhys/FockCAR.lean
assumptions:
  - The occupation basis is |00>, |10>, |01>, |11>.
  - Number operators are n_i = a_i^dagger a_i.
dependencies:
  - def-fock-vacuum-number
source_refs:
  - negele-ormsby-1988
---
**Statement.** The number operators are diagonal in the occupation basis:

`n_0 = diag(0,1,0,1)`, `n_1 = diag(0,0,1,1)`.
:::

## Proof sketches

The creation and annihilation matrices are sparse. Every CAR identity is a
finite matrix equality; checking the four-by-four entries proves it.

For mode 0, the only nonzero actions are

`a_0 |10> = |00>`, `a_0 |11> = |01>`,

`a_0^dagger |00> = |10>`, `a_0^dagger |01> = |11>`.

For mode 1, the signs are reversed when mode 0 is occupied:

`a_1 |01> = |00>`, `a_1 |11> = -|10>`,

`a_1^dagger |00> = |01>`, `a_1^dagger |10> = -|11>`.

The anticommutators then follow by direct multiplication.

## Formalization notes

The Lean target is `LoomSciPhys/FockCAR.lean`. It defines the four-dimensional
occupation space, creation/annihilation matrices, the vacuum, and number
operators. All CAR identities are kernel-checked matrix identities.

This chapter does not represent an infinite CAR algebra and does not yet
second-quantize the SSH Hamiltonian.

## Exercises

:::exercise
id: ex-fock-01
difficulty: basic
---
Write the four occupation states and the action of `a_1^dagger` on each.
:::

:::exercise
id: ex-fock-02
difficulty: basic
---
Verify `{a_0, a_1^dagger} = 0` by applying both sides to `|10>`.
:::

:::exercise
id: ex-fock-03
difficulty: intermediate
---
Explain why the mode-1 creation operator has a minus sign on `|10>` but not on
`|00>`.
:::

## Answers

:::answer
for: ex-fock-01
---
`a_1^dagger|00> = |01>`, `a_1^dagger|10> = -|11>`, and
`a_1^dagger|01> = a_1^dagger|11> = 0`.
:::

:::answer
for: ex-fock-02
---
`a_0 a_1^dagger|10> = a_0(-|11>) = -|01>`, while
`a_1^dagger a_0|10> = a_1^dagger|00> = |01>`. The sum is zero.
:::

:::answer
for: ex-fock-03
---
Creating mode 1 after mode 0 is occupied moves the new particle past an
occupied mode, producing a fermionic minus sign. For `|00>` there is no
occupied mode to cross.
:::

## Common misconceptions

- **The Fock space is not the spin chain.** It is an occupation-number space.
- **CAR is not a commutation relation.** Fermionic operators anticommute.
- **The vacuum is not the zero vector.** It is the empty-occupation state.
- **This finite model is not a thermodynamic-limit construction.**

## References

- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.
- `fetter-walecka-2003` — A. L. Fetter and J. D. Walecka, *Quantum Theory of
  Many-Particle Systems*, Dover, 2003, Ch. 1.

## Related nodes

This chapter supplies the finite Fock-space layer needed before
second-quantizing the SSH chain. It does not yet define a many-body Hamiltonian.
