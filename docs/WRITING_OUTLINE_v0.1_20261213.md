# LoomSci Formal — writing outline v0.1

Date: 2026-12-13
Status: frozen v0.1 for the E1 Part I pilot. This is a presentation outline,
not a new fact layer. It does not change theorem IDs, mechanism IDs, run IDs,
or status axes.

Reference for structure (not content): Ben Simons' Quantum Condensed Matter
Field Theory course page, which separates lectures, lecture notes, problem sets,
and past exam questions. LoomSci should make the same separation explicit:
reading chapters, formal/numerical appendices, problem sets, and a capstone.

## 1. Why an outline is needed

The current library is organized as facts, mechanisms, Lean declarations, and
numerical evidence. That is the right underlying graph, but it is not yet a
book. A reader needs a route through the graph:

- what question opens each chapter;
- which model and assumptions are fixed before any theorem;
- which statement is formalized, and what the Lean declaration actually says;
- which numerical experiment makes the statement credible;
- which exercises test understanding rather than recall;
- which source and evidence limits remain open.

The outline is therefore a **human reading order over the existing fact layer**.
It must not create duplicate facts or a second source of truth.

## 2. Audience and promise

Audience:

- advanced undergraduate or beginning graduate students in condensed matter
  and magnetism;
- readers comfortable with linear algebra and quantum mechanics;
- readers who may skip Lean on a first pass but should see where it enters;
- readers who want executable evidence, not only prose.

Promise:

> A finite, checkable introduction to condensed-matter and magnetism models,
> where every major statement has a formal counterpart, every numerical claim
> has a run manifest, and every paper reproduction states what was and was not
> reproduced.

Non-promise:

- no thermodynamic-limit claim from finite chains;
- no experimental confirmation;
- no claim that `proved` means `confirmed`;
- no claim that a numerical width matching a table is a full atomistic
  reproduction.

## 3. Book structure

The human edition should be 7 parts and 20 reading chapters. Several existing
mechanism cards become sections rather than standalone chapters. All existing
IDs remain canonical.

### Front matter

- Preface: why formal plus numerical.
- How to read this book: reading mode, formal mode, agent data, status axes.
- Notation and units: natural units, SI units, wall-width units.
- Reproducibility contract: run manifests, hashes, code links, feedback.

### Part I — Spins and finite systems

1. **Spin algebra** (`cm-spin`)
   - two-level Hilbert space;
   - Pauli matrices, commutators, `S^2` and `S_z`;
   - singlet and triplet basis.
2. **Heisenberg dimer** (`cm-heisenberg-dimer`)
   - exchange Hamiltonian;
   - singlet/triplet spectrum;
   - first typed composition edge.
3. **Three-spin triangle** (`cm-three-spin-heisenberg`)
   - frustration as a finite spectral problem;
   - what changes when the lattice is not bipartite.
- **Lab 1**: exact diagonalization of the dimer and triangle.

### Part II — Fermions and Fock space

4. **CAR and two-mode Fock space** (`cm-fock-car`)
   - occupation-number basis;
   - anticommutation and fermionic signs.
5. **N-mode Fock space** (`cm-fock-n`)
   - general occupation basis;
   - particle-number blocks.
6. **Second quantization of the SSH chain** (`cm-ssh-second-quantized`)
   - one-particle Hamiltonian to Fock lift;
   - linearity and matrix representation.
- **Lab 2**: build a Fock Hamiltonian and compare with the one-particle sector.

### Part III — The SSH chain

7. **Open SSH chain** (`cm-ssh`)
   - dimerized hopping;
   - edge and bulk intuition.
8. **Six-site chain** (`cm-ssh-six`)
   - a concrete finite example before the general case.
9. **Unified even-length chain** (`cm-ssh-chain`)
   - `2M + 2` sites;
   - parameter conventions and limits.
- **Lab 3**: exact spectrum, edge weights, and zero-mode count.

### Part IV — Symmetry and spectrum

10. **Chiral and particle-hole symmetry**
    - many-body chiral symmetry (`cm-ssh-many-body`, `cm-ssh-chiral`);
    - unified chain (`cm-ssh-chain-chiral`);
    - what symmetry does and does not protect.
11. **Block spectrum and zero-mode counting**
    - block structure (`cm-ssh-spectrum`, `cm-ssh-chain-spectrum`);
    - exact zero-mode dimension (`cm-ssh-chain-zero-modes`);
    - analytic `v = 0` spectrum.
- **Lab 4**: symmetry checks, spectral flow, and zero-mode counting.

### Part V — Dimer decomposition and additivity

12. **Nonzero dimer spectrum** (`cm-ssh-chain-dimer-spectrum`)
    - the `±w` sector.
13. **Fock dimer blocks**
    - Fock dimer spectrum (`cm-ssh-chain-fock-dimer`);
    - two-particle zero mode and local block (`cm-ssh-chain-fock-dimer-block`).
14. **Global tensor-product zero modes** (`cm-ssh-chain-global-zero`)
    - the `2^(M+2)` family;
    - what is proved and what is only a lower-dimensional family.
15. **Local operators and energy additivity**
    - local Fock block (`cm-ssh-chain-local-block`);
    - operator decomposition (`cm-ssh-chain-decomposition`);
    - global product states and additivity as the next formal target (M2b.2).
- **Lab 5**: tensor-product bookkeeping and additivity checks.

### Part VI — Numerical evidence and material scale

16. **Reproducible numerical evidence**
    - model/claim/run/reproduction schema;
    - run manifests, hashes, convergence;
    - why `numerical_status: passed` is derived, not written by hand.
17. **DMRG versus exact diagonalization**
    - `heisenberg-dmrg`;
    - finite-size scaling of the energy error;
    - bond-dimension convergence.
18. **LLG domain walls and SI materials**
    - reduced-unit LLG (`llg-domain-wall`);
    - SI-scaled Co wall benchmark (`co-domain-wall`);
    - Moreno et al. (2016) Table II;
    - explicit literature-versus-computed figure semantics.
- **Lab 6**: reproduce a paper table and write a short source audit.

### Part VII — Evidence, limits, frontier

19. **What proved means**
    - `formal_status`, `statement_audit`, `source_review_status`,
      `numerical_status`, `reproduction_status`, `evidence_status`;
    - `proved` is not `confirmed`;
    - paper-table reproduction is not a full physical reproduction.
20. **Open problems**
    - M2b.2 global product states and energy additivity;
    - interacting and longer-range chains;
    - demagnetization, shape anisotropy, 2D micromagnetics;
    - finite temperature and material-specific parameters;
    - source review and the E1 English human edition.

### Appendices

- A. Lean map: declarations, allowed axioms, and how to read a proof.
- B. Numerical schema: JSON contracts, run manifests, artifact layout.
- C. Source review checklist: what must be checked before `reviewed`.
- D. Units and conventions: reduced units, SI, wall width, energy density.

## 4. Standard chapter template

Every reading chapter uses the same eight-part template:

1. **Question**: one paragraph, one physical or mathematical puzzle.
2. **Model**: Hamiltonian or energy functional, assumptions, and limits.
3. **Definitions**: the minimum vocabulary, with IDs.
4. **Main statement**: theorem or proposition, proof sketch, and Lean declaration.
5. **Numerical lab**: one observable, one run, one figure, one status table.
6. **Exercises**: three tiers.
   - A. check understanding;
   - B. derive or calculate;
   - C. code, formalize, or audit a source.
7. **What would change my mind**: falsification or failure mode.
8. **Status and limits**: separate axes, source review, reproduction status.

A chapter should not end with a theorem without showing its evidence boundary.
A numerical page should not show a figure without a "how to read" sentence that
names literature values and computed values explicitly.

## 5. Problem sets and capstone

Problem sets should be part of the book, not an afterthought. Suggested five
sets plus a capstone:

- PS1: spin algebra and the dimer.
- PS2: Fock space and second quantization.
- PS3: SSH spectrum and zero modes.
- PS4: chiral symmetry, particle number, and dimer blocks.
- PS5: numerical evidence, convergence, and paper tables.
- Capstone: reproduce one paper table, write its source audit, state one Lean
  theorem or explain why it is not formalized, and record the evidence axes.

Each problem set should contain:

- one analytic derivation;
- one small computation;
- one code-reading or code-modification task;
- one "what does this not prove?" question.

## 6. Editorial rules

- English is canonical; Chinese is a C1 overlay. Both resolve to the same IDs.
- The fact layer stays language-neutral.
- Every theorem keeps `formal_status`, `statement_audit`, and source review
  separate.
- Every numerical claim keeps `numerical_status`, `reproduction_status`, and
  `evidence_status` separate.
- One claim-level feedback target per numerical claim.
- Figures must directly label literature and computed values; offsets used only
  for visibility must be stated.
- Paper reproductions must state the target table or figure, the units, the
  tolerance, and what was not reproduced.
- No new physics is introduced merely to make a chapter look complete.

## 7. Writing order

1. Freeze this outline as v0.1.
2. Write a one-page style guide and the chapter template.
3. Write Part I and Part II in English; add Chinese overlays only after the
   English chapter is frozen.
4. Consolidate Part III–V; decide which mechanism cards become sections.
5. Write the numerical lab manual for N1, N2, N3.1, and N3.2.
6. Run a source-review pass before calling any chapter `reviewed`.
7. Build E1; keep C1 and E0 in sync.

## 8. Open decisions

- Is the reading edition 20 chapters, or should every mechanism card remain a
  standalone chapter?
- Should Lean appear inline in every chapter, or only in a formal appendix with
  short inline pointers?
- Are problem sets required for the first E1 release, or can they follow?
- Do we want a separate solutions manual, or only exercise hints?
- Which comes first after the outline: M2b.2 formalization, N3.3 micromagnetics,
  or the source-review pass?

## 9. Status of the first implementation

The first implementation now exists:

1. this frozen outline;
2. `STYLE_GUIDE_v0.1_20261213.md` and `CHAPTER_TEMPLATE_v0.1_20261213.md`;
3. the corrected N3.2 figure semantics;
4. `SOURCE_REVIEW_CHECKLIST_v0.1_20261213.md` and the two-source pilot;
5. an E1 Part I pilot at `/formal/book/` with three chapters, Problem Set 1,
   and Lab 1.

The next decision is no longer "do we need an outline?" It is "which part of
the system should grow next?" The realistic choices are:

- **M2b.2** for formal depth;
- **N3.3** for demagnetization / 2D micromagnetics;
- **E1 Part II** for the next reading block;
- **source review sign-off** for the two pilot sources.

Do not add a new physical model merely to keep the numerical layer growing.
