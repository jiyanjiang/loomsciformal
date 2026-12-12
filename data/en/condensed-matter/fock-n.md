---
schema: loomsci.formal.chapter.v1
chapter_id: cm-fock-n
slug: fock-n
mechanism_ref: mechanisms/cm-fock-n.json
lang: en
title: N-mode Fock space and CAR
subtitle: Occupation bases, fermionic signs, and canonical anticommutation for arbitrary finite N
part: 3
part_title: Many-body foundations
order: 6
reading_minutes: 16
prerequisites:
  - cm-fock-car
  - cm-ssh
translation_status: source
updated_at: 2026-12-12
node_refs: []
---

## What this chapter asks

How do we build a Fock space for an arbitrary finite number of fermionic modes?
How are creation and annihilation operators written on the occupation basis?
And why do the canonical anticommutation relations hold for every `N`?

The previous chapter checked the two-mode case by explicit four-by-four matrices.
This chapter removes the fixed dimension: the occupation basis is indexed by
finite subsets of `Fin N`, and the CAR are proved for arbitrary `N`.

## Learning objectives

After this chapter, a reader should be able to:

1. write the `N`-mode occupation basis;
2. state the fermionic sign rule;
3. write creation and annihilation operators as finite matrices;
4. state all three CAR families for arbitrary `N`;
5. explain why the Fock-space dimension is `2^N`;
6. read the number operator from the occupation basis.

## Prerequisites

- finite sets and cardinality;
- finite-dimensional complex matrices;
- the two-mode example from `cm-fock-car`;
- no prior CAR algebra or second quantization is assumed.

## Physical picture

For `N` spinless fermionic modes, an occupation state is a finite subset

`S ⊆ {0, ..., N-1}`

of occupied modes. The corresponding basis vector is `|S>`. There are `2^N`
such states.

Creating a fermion in mode `i` adds `i` to `S`, provided `i` is empty. The
fermionic sign is

`(-1)^{# { j in S : j < i }}`,

the parity of the number of occupied modes below `i`. Annihilating mode `i`
removes `i` from `S` and uses the same sign rule.

The sign is the whole content of Fermi statistics. It forces creation and
annihilation operators to anticommute, and it makes the number operators
diagonal in the occupation basis.

This chapter is still finite-dimensional. It does not introduce a
thermodynamic limit, a continuum field, or a CAR C*-algebra.

## Definitions

:::definition
id: def-fock-n-space
lean_target: LoomSciPhys/FockN.lean
---
The `N`-mode Fock space is

`F_N = C^{2^N}`,

with occupation basis

`|S>`, `S ⊆ {0, ..., N-1}`.

Equivalently, the basis is indexed by `Finset (Fin N)`.
:::

:::definition
id: def-fock-n-operators
lean_target: LoomSciPhys/FockN.lean
---
The creation operator `a_i^dagger` acts by

`a_i^dagger |S> = 0` if `i ∈ S`,

and otherwise

`a_i^dagger |S> = (-1)^{# { j in S : j < i }} |S ∪ {i}>`.

The annihilation operator `a_i` acts by

`a_i |S> = 0` if `i ∉ S`,

and otherwise

`a_i |S> = (-1)^{# { j in S : j < i }} |S \ {i}>`.

These are finite matrices indexed by `Finset (Fin N)`.
:::

:::definition
id: def-fock-n-vacuum-number
lean_target: LoomSciPhys/FockN.lean
---
The Fock vacuum is the empty occupation state `|∅>`. The number operator for
mode `i` is

`n_i = a_i^dagger a_i`.

It is diagonal in the occupation basis, with eigenvalue `1` on states where
`i` is occupied and `0` otherwise.
:::

## Theorems

:::theorem
id: thm-fock-n-dimension
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockN.lean
lean_target: LoomSciPhys/FockN.lean
assumptions:
  - The occupation basis is indexed by Finset (Fin N).
dependencies:
  - def-fock-n-space
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** The `N`-mode Fock space has dimension

`dim F_N = 2^N`.
:::

:::theorem
id: thm-fock-n-car-creation-annihilation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockN.lean
lean_target: LoomSciPhys/FockN.lean
assumptions:
  - The Fock space has N modes with occupation basis indexed by Finset (Fin N).
  - Creation and annihilation operators use the fermionic sign rule.
dependencies:
  - def-fock-n-space
  - def-fock-n-operators
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** For arbitrary `N` and modes `i, j`,

`{a_i, a_j^dagger} = δ_{ij} 1`.
:::

:::theorem
id: thm-fock-n-car-creation-creation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockN.lean
lean_target: LoomSciPhys/FockN.lean
assumptions:
  - The Fock space has N modes with the standard occupation basis.
  - Creation operators use the fermionic sign rule.
dependencies:
  - def-fock-n-space
  - def-fock-n-operators
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** For arbitrary `N` and modes `i, j`,

`{a_i^dagger, a_j^dagger} = 0`.
:::

:::theorem
id: thm-fock-n-car-annihilation-annihilation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockN.lean
lean_target: LoomSciPhys/FockN.lean
assumptions:
  - The Fock space has N modes with the standard occupation basis.
  - Annihilation operators use the fermionic sign rule.
dependencies:
  - def-fock-n-space
  - def-fock-n-operators
source_refs:
  - negele-ormsby-1988
  - fetter-walecka-2003
---
**Statement.** For arbitrary `N` and modes `i, j`,

`{a_i, a_j} = 0`.
:::

:::theorem
id: thm-fock-n-vacuum
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockN.lean
lean_target: LoomSciPhys/FockN.lean
assumptions:
  - The Fock vacuum is the empty occupation state.
  - Annihilation operators use the fermionic sign rule.
dependencies:
  - def-fock-n-vacuum-number
source_refs:
  - negele-ormsby-1988
---
**Statement.** Every annihilation operator annihilates the vacuum:

`a_i |∅> = 0`.
:::

:::theorem
id: thm-fock-n-number
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/FockN.lean
lean_target: LoomSciPhys/FockN.lean
assumptions:
  - The occupation basis is indexed by Finset (Fin N).
  - Number operators are n_i = a_i^dagger a_i.
dependencies:
  - def-fock-n-vacuum-number
source_refs:
  - negele-ormsby-1988
---
**Statement.** For every mode `i`,

`n_i = a_i^dagger a_i`

is diagonal in the occupation basis, with eigenvalue `1` when `i` is occupied
and `0` when it is empty.
:::

## Proof sketches

The proofs are finite-dimensional but basis-independent. The key point is that
matrix multiplication against a basis vector `|S>` has only one nonzero term:
the column `S`. Therefore an operator equality can be checked on every
occupation state `|S>`.

For `{a_i, a_j^dagger}`, there are two cases.

If `i = j`, creating and then annihilating mode `i` returns `|S>` with sign
squared. The sign is `±1`, so its square is `1`.

If `i ≠ j`, both terms are nonzero only when `i` is occupied and `j` is empty.
The two terms produce the same state. Their signs differ by exactly one
fermionic crossing, so they cancel.

The creation–creation and annihilation–annihilation cases are similar: two
insertions or two removals either vanish because the same mode is repeated, or
differ by one crossing and cancel.

The dimension statement is the standard count of subsets of an `N`-element
set.

## Formalization notes

The Lean target is `LoomSciPhys/FockN.lean`. It defines:

- `NModeState N := Finset (Fin N) → ℂ`;
- `fockBasis S`, the occupation basis vector;
- `fockCreate i` and `fockAnnihilate i`, with the fermionic sign;
- `fockVacuumN`, the empty occupation state;
- `fockNumber i`, the diagonal number operator.

All six statements are kernel-checked for arbitrary `N`. The sign lemmas are
proved using finite-set cardinalities and parity; no case enumeration over `N`
is used.

This chapter does not yet define a many-body Hamiltonian. It supplies the
finite Fock-space and CAR layer needed for second quantization.

## Exercises

:::exercise
id: ex-fock-n-01
difficulty: basic
---
Write the occupation basis for `N = 3` and count its states.
:::

:::exercise
id: ex-fock-n-02
difficulty: basic
---
Compute `a_1^dagger |{0}>` and `a_1 |{0,1}>` with the sign rule.
:::

:::exercise
id: ex-fock-n-03
difficulty: intermediate
---
Explain why `a_i^dagger a_i^dagger = 0` for every mode `i`.
:::

:::exercise
id: ex-fock-n-04
difficulty: intermediate
---
Show that the number operator `n_i` has eigenvalues `0` and `1` on the
occupation basis.
:::

## Answers

:::answer
for: ex-fock-n-01
---
The basis is `|∅>`, `|{0}>`, `|{1}>`, `|{2}>`, `|{0,1}>`, `|{0,2}>`,
`|{1,2}>`, `|{0,1,2}>`. There are `2^3 = 8` states.
:::

:::answer
for: ex-fock-n-02
---
`a_1^dagger |{0}> = -|{0,1}>`, because mode `0` is occupied below mode `1`.
`a_1 |{0,1}> = -|{0}>`, by the same sign rule.
:::

:::answer
for: ex-fock-n-03
---
After the first creation, mode `i` is occupied, so the second creation is zero.
Equivalently, `{a_i^dagger, a_i^dagger} = 2 (a_i^dagger)^2 = 0`.
:::

:::answer
for: ex-fock-n-04
---
On `|S>`, `n_i` returns `|S>` when `i ∈ S` and `0` otherwise. Hence the only
eigenvalues are `1` and `0`.
:::

## Common misconceptions

- **The Fock space is not the `N`-site spin chain.** It is an occupation-number
  space of dimension `2^N`.
- **The sign is not optional.** Without it, the operators would be bosonic.
- **The vacuum is not the zero vector.** It is the empty occupation state.
- **CAR does not require a thermodynamic limit.** The finite `N` statement is
  already exact.
- **This chapter does not second-quantize SSH yet.** It only supplies the Fock
  and CAR infrastructure.

## References

- `negele-ormsby-1988` — J. W. Negele and H. Orland, *Quantum Many-Particle
  Systems*, Addison-Wesley, 1988, Ch. 1.
- `fetter-walecka-2003` — A. L. Fetter and J. D. Walecka, *Quantum Theory of
  Many-Particle Systems*, Dover, 2003, Ch. 1.

## Related nodes

This chapter generalizes `cm-fock-car` from two modes to arbitrary finite `N`.
It is the direct prerequisite for second-quantizing the four-site SSH chain.
