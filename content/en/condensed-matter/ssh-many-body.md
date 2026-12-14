---
schema: loomsci.formal.chapter.v1
chapter_id: cm-ssh-many-body
slug: ssh-many-body
mechanism_ref: mechanisms/cm-ssh-many-body.json
lang: en
title: SSH many-body structure
subtitle: Particle-number conservation and Hermiticity of the second-quantized chain
part: 3
part_title: Many-body foundations
order: 8
reading_minutes: 13
prerequisites:
  - cm-ssh-second-quantized
  - cm-fock-n
translation_status: source
updated_at: 2026-12-12
node_refs:
  - cm-ssh-second-quantized
  - cm-fock-n
---

## What this chapter asks

Does the second-quantized SSH Hamiltonian conserve the total particle number?
Is it Hermitian when the single-particle hoppings are real? And why do these
properties follow from the fermionic bilinear structure?

This chapter adds two structural theorems to the SSH second-quantization
layer. It does not compute the many-body spectrum or introduce interactions.

## Learning objectives

After this chapter, a reader should be able to:

1. write the total number operator on the finite Fock space;
2. explain why every `c_i† c_j` preserves occupation cardinality;
3. state `[\hat N, H_F] = 0`;
4. explain why `(c_i† c_j)† = c_j† c_i`;
5. state the Hermiticity theorem for real SSH hoppings.

## Prerequisites

- the second-quantized SSH Hamiltonian from `cm-ssh-second-quantized`;
- the finite CAR representation from `cm-fock-n`;
- the Hermiticity of the single-particle SSH matrix for real hoppings.

## Physical picture

A non-interacting fermionic Hamiltonian moves particles between modes. Each
term

`c_i† c_j`

removes a particle from mode `j` and creates one in mode `i`. If `i = j`, it
simply counts the occupation of mode `i`. In either case the total number of
particles does not change.

The total number operator is diagonal in the occupation basis:

`\hat N |S> = |S| |S>`.

Since every bilinear preserves the occupation cardinality, `\hat N` commutes with
every `c_i† c_j`, and therefore with the whole second-quantized SSH
Hamiltonian:

`\hat N H_F = H_F \hat N`.

Hermiticity has a parallel algebraic origin. The adjoint of `c_i† c_j` is
`c_j† c_i`. If the single-particle matrix is Hermitian, summing these
bilinears with the same coefficients gives a Hermitian Fock-space operator.

For real `v` and `w`, the four-site SSH matrix is Hermitian, so `H_F(v,w)` is
Hermitian on the 16-dimensional Fock space.

This chapter still does not:

- diagonalize the many-body Hamiltonian;
- construct the full Fock-space chiral or particle-hole operator;
- add interactions;
- take a thermodynamic limit.

## Definitions

:::definition
id: def-ssh-total-number
lean_target: LoomSciPhys/SecondQuantizationProperties.lean
---
The total number operator on the four-mode Fock space is

`\hat N = ∑_{i=0}^3 c_i† c_i`.

In the occupation basis it is diagonal:

`\hat N |S> = |S| |S>`,

where `|S|` is the number of occupied modes.
:::

:::definition
id: def-ssh-fock-hermitian
lean_target: LoomSciPhys/SecondQuantizationProperties.lean
---
A Fock-space matrix `A` is Hermitian when

`A† = A`.

For `H_F(v,w)`, Hermiticity means that the second-quantized operator has real
expectation values and a real spectrum, as a finite matrix.
:::

## Theorems

:::theorem
id: thm-ssh-fock-number-conservation
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHManyBody.lean
lean_target: LoomSciPhys/SSHManyBody.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - H_F is the second-quantized SSH Hamiltonian.
  - \hat N is the total occupation number operator.
dependencies:
  - def-ssh-total-number
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** The total number operator commutes with the second-quantized
SSH Hamiltonian:

`\hat N H_F(v,w) = H_F(v,w) \hat N`.
:::

:::theorem
id: thm-ssh-fock-hermitian
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/SSHManyBody.lean
lean_target: LoomSciPhys/SSHManyBody.lean
assumptions:
  - The chain has four sites with open boundary conditions.
  - The hopping amplitudes v and w are real.
  - H_F is the second-quantized SSH Hamiltonian.
dependencies:
  - def-ssh-fock-hermitian
source_refs:
  - su-schrieffer-heeger-1979
  - asboth-2016
---
**Statement.** For real `v` and `w`, the second-quantized SSH Hamiltonian is
Hermitian:

`H_F(v,w)† = H_F(v,w)`.
:::

## Proof sketches

**Number conservation.** The total number operator is diagonal with eigenvalue
`|S|` on `|S>`. The bilinear `c_i† c_j` either vanishes or replaces one
occupied mode by another, so the output occupation state has the same
cardinality. Therefore `\hat N` and `c_i† c_j` commute. Summing over `i` and `j`
with coefficients `H_ij` gives `[\hat N, H_F] = 0`.

**Hermiticity.** On matrix entries,

`(c_i† c_j)† = c_j† c_i`.

The adjoint of

`∑_{i,j} H_ij c_i† c_j`

is therefore

`∑_{i,j} star(H_ij) c_j† c_i`.

If `H` is Hermitian, `star(H_ij) = H_ji`. Reindexing the sum gives back
`H_F`. The single-particle SSH matrix is Hermitian for real `v,w`, so the
second-quantized matrix is Hermitian as well.

## Formalization notes

The generic results live in
`LoomSciPhys/SecondQuantizationProperties.lean`:

- `totalNumber`, the diagonal total occupation operator;
- `secondQuantized_number_conservation`;
- `fockCreate_conjTranspose`, `fockAnnihilate_conjTranspose`;
- `secondQuantized_isHermitian`.

The SSH-specific wrappers live in `LoomSciPhys/SSHManyBody.lean`:

- `ssh_fock_number_conservation`;
- `ssh_fock_hermitian`.

The proofs are finite-dimensional. They use the occupation basis and the CAR
representation; no thermodynamic limit or functional-analytic domain theory is
involved.

## Exercises

:::exercise
id: ex-ssh-many-01
difficulty: basic
---
What is the eigenvalue of the total number operator on the Fock state
`|{0,2}>`?
:::

:::exercise
id: ex-ssh-many-02
difficulty: basic
---
Compute the adjoint of `c_2† c_1`.
:::

:::exercise
id: ex-ssh-many-03
difficulty: intermediate
---
Explain why every term `c_i† c_j` preserves the total occupation number.
:::

:::exercise
id: ex-ssh-many-04
difficulty: intermediate
---
Why does Hermiticity of the single-particle matrix imply Hermiticity of the
second-quantized matrix?
:::

## Answers

:::answer
for: ex-ssh-many-01
---
The state has two occupied modes, so the eigenvalue is `2`.
:::

:::answer
for: ex-ssh-many-02
---
`(c_2† c_1)† = c_1† c_2`.
:::

:::answer
for: ex-ssh-many-03
---
`c_j` removes one particle and `c_i†` creates one. If `i = j`, the two
operations cancel in the number sector; otherwise one mode is replaced by
another. The occupation cardinality is unchanged.
:::

:::answer
for: ex-ssh-many-04
---
The adjoint of `H_F = ∑ H_ij c_i† c_j` is `∑ star(H_ij) c_j† c_i`. For a
Hermitian `H`, `star(H_ij) = H_ji`; reindexing the sum gives `H_F` again.
:::

## Common misconceptions

- **Number conservation is not the same as a fixed particle number.** The
  Hamiltonian preserves each particle-number sector but does not choose one.
- **Hermiticity is not automatic for complex hoppings.** It requires the
  single-particle matrix to be Hermitian.
- **The Fock-space matrix is 16 by 16.** Hermiticity is a finite matrix
  statement here.
- **This is not a full many-body solution.** It gives structural properties,
  not the spectrum.

## References

- `su-schrieffer-heeger-1979` — W. P. Su, J. R. Schrieffer, and A. J. Heeger,
  “Solitons in polyacetylene,” *Physical Review Letters* 42, 1698 (1979).
- `asboth-2016` — J. K. Asbóth, L. Oroszlány, and A. Pályi, *A Short Course on
  Topological Insulators*, Lecture Notes in Physics 919, Springer, 2016.

## Related nodes

This chapter extends `cm-ssh-second-quantized` with two structural theorems.
The next natural step is the many-body lift of the chiral or particle-hole
symmetry, followed by the many-body spectrum and then interacting or
longer-chain models.
