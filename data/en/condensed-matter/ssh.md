---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh
slug: ssh
mechanism_ref: mechanisms/cm-ssh.json
lang: en
title: SSH open chain
subtitle: Four-site dimerized hopping, chiral symmetry, and finite-chain zero modes
part: 2
part_title: Topology and finite chains
order: 4
reading_minutes: 14
prerequisites:
  - cm-spin
  - cm-heisenberg-dimer
translation_status: source
updated_at: 2026-12-12
node_refs: []
---

## What this chapter asks

What is the simplest finite SSH chain? How does alternating hopping produce a
chiral symmetry? When does an open chain have an exact zero mode, and when is
the zero mode absent?

This chapter stays at the single-particle matrix layer. It does not introduce
Fock space, second quantization, a winding number, or a thermodynamic limit.

## Learning objectives

After this chapter, a reader should be able to:

1. write the four-site open SSH Hamiltonian;
2. identify the chiral operator;
3. show that the spectrum is symmetric about zero;
4. identify the edge zero modes at `v = 0`;
5. explain why `v != 0` removes the zero mode.

## Prerequisites

- finite-dimensional complex matrices;
- eigenvalues and eigenvectors;
- the idea of a single-particle tight-binding chain;
- no prior knowledge of topological band theory is required.

## Physical picture

The SSH chain has two sites per unit cell in the infinite limit. On a finite
open chain, the simplest non-trivial example has four sites and alternating
hoppings `v, w, v`.

When the outer bonds vanish (`v = 0`), the end sites decouple and become exact
zero modes. When `v` is nonzero, the zero modes disappear. This is the
finite-chain precursor of the SSH edge phenomenon; the present chapter does
not yet formulate bulk-boundary correspondence.

## Definitions

:::definition
id: def-ssh-state-space
lean_target: LoomSciPhys/SSH.lean
---
The four-site single-particle state space is

`H_SSH = C^4`,

with site basis `|0>, |1>, |2>, |3>`.

The Hamiltonian acts by matrix-vector multiplication on this space.
:::

:::definition
id: def-ssh-hamiltonian
lean_target: LoomSciPhys/SSH.lean
---
The four-site open SSH Hamiltonian is

`H(v,w) = v (|0><1| + |1><0|) + w (|1><2| + |2><1|) + v (|2><3| + |3><2|)`.

In the site basis it is the matrix

`[[0, v, 0, 0], [v, 0, w, 0], [0, w, 0, v], [0, 0, v, 0]]`.

All parameters are single-particle hopping amplitudes. There is no on-site
potential, interaction, or spin label.
:::

:::definition
id: def-ssh-chiral-operator
lean_target: LoomSciPhys/SSH.lean
---
The chiral operator is

`Gamma = diag(1, -1, 1, -1)`.

It satisfies `Gamma^2 = I` and anticommutes with the Hamiltonian in the sense
`Gamma H Gamma = -H`.
:::

## Theorems

:::theorem
id: thm-ssh-hamiltonian-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSH.lean
lean_target: LoomSciPhys/SSH.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The hopping amplitudes v and w are real.
  - The Hamiltonian has no on-site potential.
dependencies:
  - def-ssh-state-space
  - def-ssh-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For real `v` and `w`, the four-site open SSH Hamiltonian is
Hermitian.
:::

:::theorem
id: thm-ssh-chiral-symmetry
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSH.lean
lean_target: LoomSciPhys/SSH.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The chiral operator is diag(1, -1, 1, -1).
  - The Hamiltonian is the four-site SSH matrix.
dependencies:
  - def-ssh-hamiltonian
  - def-ssh-chiral-operator
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The chiral operator satisfies `Gamma H Gamma = -H`.
:::

:::theorem
id: thm-ssh-spectrum-symmetric
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSH.lean
lean_target: LoomSciPhys/SSH.lean
assumptions:
  - H is the four-site SSH Hamiltonian.
  - Gamma H Gamma = -H.
  - Gamma squared is the identity.
dependencies:
  - thm-ssh-chiral-symmetry
source_refs:
  - asboth-2016
---
**Statement.** If `H psi = E psi`, then `H (Gamma psi) = -E (Gamma psi)`.
Thus the spectrum is symmetric about zero.
:::

:::theorem
id: thm-ssh-zero-modes
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSH.lean
lean_target: LoomSciPhys/SSH.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The outer hopping v is zero.
  - The left and right edge states are site 0 and site 3.
dependencies:
  - def-ssh-state-space
  - def-ssh-hamiltonian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** At `v = 0`, the left edge state `|0>` and the right edge state
`|3>` are exact zero modes of `H(0,w)`.
:::

:::theorem
id: thm-ssh-no-zero-modes
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSH.lean
lean_target: LoomSciPhys/SSH.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The outer hopping v is nonzero.
  - The middle hopping w is also nonzero.
dependencies:
  - def-ssh-hamiltonian
source_refs:
  - asboth-2016
---
**Statement.** If `v != 0` and `w != 0`, the only zero mode of the four-site
open SSH Hamiltonian is the zero vector.
:::

## Proof sketches

**Chiral symmetry.** The matrix has nonzero entries only between sites of
opposite parity. Conjugating by `diag(1, -1, 1, -1)` changes the sign of every
hopping term.

**Symmetric spectrum.** From `Gamma H Gamma = -H` and `Gamma^2 = I`, the
Hamiltonian anticommutes with `Gamma`. If `H psi = E psi`, then
`H (Gamma psi) = -E (Gamma psi)`.

**Zero modes at `v = 0`.** The Hamiltonian decouples into isolated sites `0`
and `3` and a dimer on sites `1` and `2`. Both edge states are annihilated.

**No zero mode for `v != 0`.** Write `H psi = 0` in components. The first and
last rows give `v psi_1 = 0` and `v psi_2 = 0`, so `psi_1 = psi_2 = 0` when
`v != 0`. The middle rows then give `v psi_0 = 0` and `v psi_3 = 0`, hence
`psi_0 = psi_3 = 0`. Thus `psi = 0`.

## Formalization notes

The Lean target is `LoomSciPhys/SSH.lean`. It defines the four-site matrix,
the chiral operator, explicit edge states, and kernel-checked proofs of
Hermiticity, chiral symmetry, spectral pairing, zero modes, and absence of
zero modes.

The formalization does not define a winding number, a bulk Hamiltonian, or a
thermodynamic limit. Those belong to a later layer.

## Exercises

:::exercise
id: ex-ssh-01
difficulty: basic
---
Write the four-site SSH matrix for `v = 1`, `w = 2` and compute its action on
the edge state `|0>`.
:::

:::exercise
id: ex-ssh-02
difficulty: basic
---
Verify that `Gamma H Gamma = -H` by checking one `v` bond and one `w` bond.
:::

:::exercise
id: ex-ssh-03
difficulty: intermediate
---
Explain why setting `v = 0` produces zero modes but setting `w = 0` does not
for this four-site open chain.
:::

## Answers

:::answer
for: ex-ssh-01
---
The matrix is

`[[0, 1, 0, 0], [1, 0, 2, 0], [0, 2, 0, 1], [0, 0, 1, 0]]`.

It maps `|0>` to `|1>`, so `|0>` is not a zero mode when `v = 1`.
:::

:::answer
for: ex-ssh-02
---
On a `v` bond, the two sites have opposite chirality, so conjugation gives a
minus sign. The same happens on a `w` bond. Since every nonzero entry is a
hopping between opposite chiralities, the whole matrix changes sign.
:::

:::answer
for: ex-ssh-03
---
At `v = 0`, sites `0` and `3` are isolated and give zero modes. At `w = 0`,
sites `0,1` and `2,3` form two dimers; each dimer has eigenvalues `±v`, so no
zero mode remains.
:::

## Common misconceptions

- **The finite open chain is not the infinite SSH model.** There is no
  Brillouin zone or winding number in this chapter.
- **The zero mode is not topologically protected in this formalization.** The
  chapter proves a finite matrix statement, not bulk-boundary correspondence.
- **`v = 0` and `w = 0` are not symmetric for this chain.** The chosen open
  chain has outer bonds `v`, so only `v = 0` produces edge zero modes.
- **A Lean proof is not an experimental confirmation.**

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  *Solitons in Polyacetylene*, Phys. Rev. Lett. 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi,
  *A Short Course on Topological Insulators*, Springer, 2016, Ch. 1.

## Related nodes

This chapter starts the finite-chain/topology part of the library. It uses the
same single-particle matrix layer as `cm-spin` and `cm-heisenberg-dimer`, but
it does not yet introduce many-body or bulk-boundary structure.
