# loomsciformal

LoomSci Formal: a bilingual, machine-readable textbook for formal condensed
matter and magnetism.

Current release node: **UI — two-column home feed (latest 6), two-column archive, daily triage design, v0.44.0**, notation `v0.1.3`.
The formal M2b.1 node remains v0.21.1. Three target numerical sources are
reviewed by Agent Alice; mechanisms and other source cards remain pending. The
public site is C1-only with an English project portal. The full English human
edition remains future work.

- English is the canonical content language.
- The Chinese human edition is built under `/formal/zh/`.
- The C1 Chinese teaching layers are built at `/formal/zh/part-1/`, `/formal/zh/part-2/`, and `/formal/zh/part-3/`.
- Standard knowledge cards live in `library/knowledge_cards/`; the Chinese home page shows the latest 6 in a two-column reverse-chronological feed (one column on narrow screens), and `/formal/zh/knowledge-cards/` provides a paginated archive at 30 cards per page.
- R3a is explicitly a partial reproduction: exact sector counts and closed-form BDI gap reproduced; the paper's observed quasienergy gap is not independently resolved.
- The English E1 Part I source artifact is frozen, but it is not published as a public route in this phase.
- Lean 4.12.0 and Mathlib `v4.12.0` are installed locally.
- `lean/LoomSciPhys/Spin.lean` contains definitions and kernel-checked proofs for the six `cm-spin` theorem statements.
- `lean/LoomSciPhys/HeisenbergDimer.lean` contains the dimer Hamiltonian and its singlet/triplet spectrum.
- `cm-spin` and `cm-heisenberg-dimer` each have a typed mechanism card.
- `cm-spin` has a `typed` composition edge to `cm-heisenberg-dimer`.
- The two-spin formalization uses explicit 4x4 matrices in the ordered basis
  `|up up>, |up down>, |down up>, |down down>`.

## Framework specification

The architecture for current and future chapters is fixed in:

```text
docs/FORMAL_FRAMEWORK_SPEC_v1.0_20261211.md
```

It defines the human reading layer, the agent file contract, URL layout,
status semantics, MathJax support, and the stepwise rollout.

## Structure

```text
content/en/condensed-matter/ English canonical Markdown
content/en/book/             frozen E1 derivative artifact (out of current scope)
content/en/mechanisms/       Typed mechanism cards (English)
content/en/references.json   Shared reference keys
content/zh/condensed-matter/ C1 Chinese translation overlays by section/block ID
content/zh/part-1/           C1 Part I teaching layer
content/zh/part-2/           C1 Part II teaching layer
content/zh/part-3/           C1 Part III teaching layer
library/notation/            Notation mother/subsystem/fusion seed and templates
data/en/                     Generated English agent data
data/facts/                  Language-neutral fact export
library/                     Numerical models, claims, runs, reproductions
numerics/                    Executable numerical evidence (separate env)
db/                          SQLite schema, migrations, snapshots
scripts/fact_db.py           Fact-database lifecycle commands
scripts/fact_layer_io.py     Legacy import, fact export, parity
scripts/backup_to_taa.py     Off-repo TAA backup
schemas/                     JSON Schemas for the numerical layer
lean/                        Lean 4.12 package (LoomSciPhys)
data/en/mechanisms/          Per-mechanism JSON
scripts/build.py             Build and validation
scripts/build_public.py      Public preview and agent data mirror
scripts/check_lean.py        Lean declaration and axiom audit
scripts/build_library.py     Numerical library validation and export
scripts/verify.sh            Full formal build, test, DB, and Lean gate
scripts/verify_numerics.sh   Numerical smoke tests and SSH ED run
site/formal.css              Public preview stylesheet
llms.txt                     Agent navigation, English only
```

## Database-first fact layer

The production direction is a SQLite fact layer that exports agent JSON/TXT and
renders the Chinese edition. The schema and CLI foundation are in `db/` and
`scripts/fact_db.py`:

```bash
python3 scripts/fact_db.py init
python3 scripts/fact_db.py import --replace
python3 scripts/fact_db.py validate
python3 scripts/fact_db.py export --out dist/fact_layer
python3 scripts/fact_db.py parity --report dist/db_parity.json
python3 scripts/fact_db.py backup
python3 scripts/fact_db.py snapshot
```

The importer, deterministic fact export, and entity-level parity gate are
implemented. The renderer is not yet cut over to the database; the current JSON
files remain the site build input until Phase D. See:

- `docs/LOOMSCI_BLUEPRINT_v1.0_20261214.md`
- `docs/DATABASE_ARCHITECTURE_v1.0_20261214.md`
- `docs/NAVIGATION_SPEC_v0.1_20261214.md`
- `docs/DB_PARITY_2026-12-14.md`
- `docs/SOP_CONTENT_AND_EVIDENCE_v1.0_20261214.md`
- `docs/SOP_RELEASE_AND_OPERATIONS_v1.0_20261214.md`
- `docs/TAA_BACKUP_SOP_v1.0_20261214.md`
- `db/README.md`

## Build and verify

Full formal verification:

```bash
scripts/verify.sh
```

This runs the Python build, the numerical-library export, the `unittest` suite,
and the Lean axiom audit. The same gate is defined in
`.github/workflows/verify.yml` for any remote that hosts this repository.

Numerical verification (requires NumPy):

```bash
python3 -m pip install -r numerics/requirements.txt
scripts/verify_numerics.sh
```

The numerical layer is deliberately separate from the Lean package.

Content/agent data only:

```bash
python3 scripts/build.py
```

Python tests only:

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

Lean package only:

```bash
cd lean
~/.elan/bin/lake build
```

The Python build:

- parses the chapter front matter and typed blocks;
- validates theorem IDs, dependencies, references, and status values;
- rejects CJK text in agent data;
- validates mechanism objects, laws, domains, statuses, and composition edges;
- writes `data/en/index.json`;
- writes `data/en/theorems.json`;
- writes `data/en/mechanisms.json`;
- writes `data/en/mechanisms/<mechanism_id>.json`;
- writes the per-chapter JSON and Markdown mirror;
- regenerates `llms.txt`.

The Lean build checks `LoomSciPhys/Spin.lean` and
`LoomSciPhys/HeisenbergDimer.lean` against Mathlib `v4.12.0`.
Do not build Mathlib from source; the precompiled cache is already staged.

## Public preview

Build the E0 agent mirror and the human preview:

```bash
python3 scripts/build_public.py --out ../loomsci_com/formal
```

The public output contains:

```text
/formal/                         language relay
/formal/zh/                      C1 Chinese human edition
/formal/zh/status/               Chinese theorem → Lean audit
/formal/zh/mechanisms/           Chinese mechanism summaries
/formal/condensed-matter/        English canonical preview
/formal/data/en/**               byte-identical agent data
/formal/llms.txt                 agent navigation
/formal/artifacts/               optional Lean source archive
```

C1 uses Chinese chapter bodies, definitions, theorem statements, exercises,
answers, and status notes. MathJax renders `$...$` / `$$...$$` formulas.
Headings, theorem IDs, Lean declarations, and agent JSON remain shared with the
English canonical edition.

Chapter pages default to **reading mode** and expose a `?view=formal`
link/button for the full formal view. Agent pages are not separate HTML pages;
every page points to `/formal/llms.txt` and the JSON contract.

## Agent entry points

```text
/formal/llms.txt
/formal/data/en/index.json
/formal/data/en/theorems.json
/formal/data/en/mechanisms.json
/formal/data/en/mechanisms/cm-spin.json
/formal/data/en/references.json
/formal/data/en/condensed-matter/spin.json
/formal/data/en/condensed-matter/spin.md
/formal/data/en/mechanisms/cm-heisenberg-dimer.json
/formal/data/en/condensed-matter/heisenberg-dimer.json
/formal/data/en/condensed-matter/heisenberg-dimer.md
```

## Lean package

```text
lean/
  lean-toolchain        leanprover/lean4:v4.12.0
  lakefile.lean         package «loomsci-phys» + Mathlib v4.12.0
  LoomSciPhys.lean      library root
  LoomSciPhys/Spin.lean spin-1/2 and two-spin definitions/proofs
  LoomSciPhys/HeisenbergDimer.lean dimer Hamiltonian and spectrum proofs
```

No Mathlib source build is used. `lake exe cache get` staged the precompiled
Mathlib artifacts; `lake build` checks this package only.

## Status semantics

`formal_status` describes the Lean statement/proof state, not physical
confirmation:

```text
unstated
statement_review
proof_open
proved
```

`statement_audit` is separate:

```text
pending
passed
flagged
```

Mechanism statuses are also separate:

```text
source_review_status: pending | reviewed | flagged
numerical_status:    not_run | passed | failed | not_applicable
composition_status:  none | candidate | typed | verified
evidence_status:     open | partial | supported | confirmed
```

All eighty theorem statements in the twenty-one chapters are currently `proved` and
`statement_audit: passed`. The Lean sources are under `lean/LoomSciPhys/`.

## First chapter

`cm-spin` — Spin algebra: spin-1/2, Pauli matrices, and the two-spin
singlet/triplet.

`cm-heisenberg-dimer` — Heisenberg exchange on two spins, singlet/triplet
energies, and the singlet-triplet gap.

`cm-spin` contains six theorem statements with informal proof sketches and
kernel-checked Lean counterparts.

The mechanism card records:

- objects and their fields/domains;
- parameters and chapter-level conditions;
- six laws with source/domain/Lean target/status;
- one `typed` composition edge to `cm-heisenberg-dimer`;
- SHA-256 hashes of the chapter, mechanism card, and references.


## Second chapter and composition

`cm-heisenberg-dimer` — exchange coupling, singlet/triplet splitting, and the
two-spin spectrum.

The `cm-spin` mechanism card records a `typed` composition edge to
`cm-heisenberg-dimer`. The interface is the two-spin state space plus the
singlet/triplet basis; the dimer adds `H = J S_1 dot S_2` and its spectrum.


## Third chapter and multi-edge interaction

`cm-three-spin-heisenberg` — symmetric three-spin Heisenberg triangle. The
quartet has energy `3J/4`, the two doublets have energy `-3J/4`, and the
doublet is lower for `J > 0`. This is the first three-body interaction graph
in the formal library.


## Fourth chapter and finite-chain topology

`cm-ssh` — four-site open SSH chain. The chapter formalizes the single-particle
matrix, chiral symmetry, symmetric spectrum, edge zero modes at `v = 0`, and
the absence of nonzero zero modes when `v != 0`. It deliberately stops before
Fock space, winding number, and bulk-boundary correspondence.


## Fifth chapter and many-body infrastructure

`cm-fock-car` — two-mode finite Fock space and canonical anticommutation. It
defines explicit creation/annihilation matrices, verifies all three CAR
families, identifies the vacuum, and proves the number operators are diagonal.
It is infrastructure for later second quantization, not a thermodynamic-limit
construction.


## Sixth chapter and N-mode Fock space

`cm-fock-n` — arbitrary finite `N`-mode Fock space and CAR. Occupation states
are finite subsets of `Fin N`; creation/annihilation matrices carry the
fermionic sign; all three CAR families, vacuum annihilation, diagonal number
operators, and the `2^N` dimension are proved for arbitrary `N`.


## Seventh chapter and SSH second quantization

`cm-ssh-second-quantized` — finite second quantization of the four-site SSH
chain. It defines `H_F = ∑ H_ij c_i† c_j`, proves that the one-particle sector
is exactly the single-particle SSH matrix, and lifts the `v = 0` edge zero
modes to exact Fock-space zero modes.


## Eighth chapter and SSH many-body structure

`cm-ssh-many-body` — particle-number conservation and Hermiticity of the
second-quantized SSH chain. It proves `[N, H_F] = 0` for arbitrary finite
hoppings and `H_F` Hermitian for real hoppings.


## Ninth chapter and SSH chiral/particle-hole symmetry

`cm-ssh-chiral` — many-body chiral and particle-hole symmetry of the
second-quantized SSH chain. It constructs the Fock-space chiral involution,
proves `U H_F U = -H_F`, derives the `E ↔ -E` spectral pairing, and defines an
antiunitary particle-hole map for real hoppings.


## Tenth chapter and SSH many-body spectrum structure

`cm-ssh-spectrum` — particle-number block structure and elementary zero modes.
It proves that `H_F` preserves every total-number eigenspace, that the vacuum
and fully occupied states are zero modes, and that the sector dimensions are
`1, 4, 6, 4, 1`.


## Eleventh chapter and six-site SSH extension

`cm-ssh-six` — six-site open SSH chain with hoppings `v,w,v,w,v`. It proves
single-particle Hermiticity, chiral symmetry, the one-particle-sector
equivalence, edge zero modes at `v = 0`, particle-number conservation,
Fock-space Hermiticity, and the six-mode sector dimensions
`1,6,15,20,15,6,1`.


## Twelfth chapter and unified SSH chain

`cm-ssh-chain` — unified even-length open SSH chain with `2M+2` sites and
hopping pattern `v,w,...,v`. It proves uniform Hermiticity, chiral symmetry,
edge zero modes at `v = 0`, one-particle-sector equivalence, Fock edge zero
modes, particle-number conservation, Fock Hermiticity, and sector dimensions.


## Thirteenth chapter and unified chiral/particle-hole symmetry

`cm-ssh-chain-chiral` — unified many-body chiral and particle-hole symmetry for
the `2M+2`-site chain. It proves the chiral involution, uniform sign reversal,
spectral pairing `E ↔ -E`, and the antiunitary particle-hole relation for real
hoppings.


## Fourteenth chapter and unified block/zero-mode structure

`cm-ssh-chain-spectrum` — number-block preservation, vacuum and full-state zero
modes, and the four-dimensional edge zero subspace at `v = 0` for the unified
`2M+2`-site chain.


## Fifteenth chapter and exact zero-mode dimension

`cm-ssh-chain-zero-modes` — exact one-particle zero-mode dimension of the
unified chain at `v = 0`. It proves every zero mode vanishes on the dimer sites,
so the one-particle zero-mode space is exactly the two-dimensional edge span.


## Sixteenth chapter and nonzero dimer spectrum

`cm-ssh-chain-dimer-spectrum` — exact `w` and `-w` dimer eigenpairs at
`v = 0`, completing the single-particle spectrum of the unified chain together
with the two edge zero modes.


## Seventeenth chapter and Fock dimer spectrum

`cm-ssh-chain-fock-dimer` — Fock lifts of the symmetric and antisymmetric
dimer states, with one-particle energies `w` and `-w`. These are the
one-particle tensor-product factors of the `v = 0` many-body spectrum.


## Eighteenth chapter and two-particle dimer zero mode

`cm-ssh-chain-fock-dimer-block` — the fully occupied dimer state is a zero
mode at `v = 0`, completing the local dimer Fock block spectrum
`0,w,-w,0`. It also records the LaTeX overlay repair for C1 pages.


## Nineteenth chapter and global tensor-product zero modes

`cm-ssh-chain-global-zero` — every dimer-closed occupation state is a zero
mode at `v = 0`, giving a global `2^(M+2)` zero-energy tensor-product family.


## Milestone M1

Milestone M1 is frozen, and M2a (local Fock block spectrum plus global
zero-energy tensor family) is complete. M2b.1 (local dimer operator
decomposition) is complete; the full M2b.2 cross-dimer tensor decomposition is
not started. See `docs/PHASE_ROADMAP_2026-12-12.md`.


## Twentieth chapter and local Fock block spectrum

`cm-ssh-chain-local-block` — the complete local dimer Fock block spectrum
`0,w,-w,0`, combining the vacuum, one-particle dimer modes, and the two-particle
dimer zero mode.


## Twenty-first chapter and local dimer operator decomposition

`cm-ssh-chain-decomposition` — at `v = 0`, both the single-particle
Hamiltonian and its Fock lift decompose into independent local dimer blocks.
This is the operator-level prerequisite for global energy additivity.


## Numerical vertical slice N1

The first numerical evidence module is `ssh-chain-ed`: a finite open SSH chain
exact-diagonalization run with a deterministic run manifest, analytic `v = 0`
spectrum validation, edge-zero-mode checks, chiral-symmetry checks, and a human
page at `/formal/numerics/ssh-chain-ed/`.

```text
1 model
1 claim
1 run
1 reproduction record
```

The numerical layer keeps `proved`, `numerically supported`, `reproduced`, and
`confirmed` as separate axes. It does not change the formal theorem structure.


## N1.1 numerical packaging

The numerical layer now has a Chinese companion page at `/formal/zh/numerics/`,
a separate numerical artifact (`loomsciformal-numerics-<version>.tar.gz`), and a
bootstrap entry point:

```bash
cd numerics
./bootstrap.sh
make test
```

The numerical artifact contains schemas, library records, executable code, run
outputs, and the numerical framework specification.


## N2 DMRG/MPS pilot

The second numerical slice is `heisenberg-dmrg`: TeNPy finite-system DMRG for
the open spin-1/2 Heisenberg chain, compared with dense exact diagonalization
for `N = 6, 8, 10`, with a bond-dimension stability check at `N = 10`.

The claim is numerical only (`formal_status: unstated`); it does not add a Lean
theorem. The numerical layer keeps `numerical_status`, `reproduction_status`,
`source_review_status`, and `evidence_status` separate.


## GitHub feedback

- Formal, numerical, source, and code feedback: `jiyanjiang/loomsciformal` Issues.
- Open questions and method discussion: `jiyanjiang/loomsciformal` Discussions.
- Website rendering or deployment issues: `jiyanjiang/loomsci_com` Issues.
- Release artifacts: GitHub Releases of `jiyanjiang/loomsciformal`.

The fact layer is language-neutral; see `docs/FACT_LAYER_SPEC_v0.1.md`.


## N1.2 minimal template

- canonical fact export: `/formal/data/facts/`;
- unified feedback index: `/formal/data/en/feedback/index.json`;
- `ssh-chain-ed` now has a natural-language narrative, an inline SVG figure,
a code section, and one claim-level feedback target shared by English and
Chinese pages.


## N1.2 template rollout

The N1.2 template now covers both numerical modules: `ssh-chain-ed` and
`heisenberg-dmrg`. Each has a natural-language narrative, an inline SVG figure,
a code section, and one claim-level feedback target shared by English and
Chinese pages.


## N2.1 paper reproduction

The first real paper reproduction is Table I of Wojtkiewicz and Skolasiński
(2014), arXiv:1410.5322: open-chain Heisenberg ground-state energies for
N=6,8,10. The source card, reference values, run comparison, and agent-review
record are recorded in the numerical library.


## N3.1 micromagnetic benchmark

The first micromagnetics slice is `llg-domain-wall`: a reduced-unit 1D LLG
relaxation of a 180-degree domain wall with exchange and easy-axis anisotropy.
It is compared with the analytic wall width Delta=1 and energy sigma=4, with
mesh and time-step convergence. It does not include demagnetization, finite
temperature, SI material parameters, or a paper reproduction.


## N3.2 SI-unit Co paper-table reproduction

The second micromagnetics slice is `co-domain-wall`: the N3.1 RK4 kernel is
rescaled with the SI wall-width unit `Delta = sqrt(A/K)` and compared with the
T = 0 K HCP Co values in Table II of Moreno et al. (2016),
DOI `10.1103/PhysRevB.94.104433`. The six target widths cover three ab initio
parameter sets and the in-plane / c-axis exchange stiffnesses. The computed
widths agree within 2%; the maximum relative error is below 0.8%.

The paper table is reproduced through its analytic Bloch-wall relation, not a
full atomistic simulation. The model remains 1D and does not include
demagnetization, saturation magnetization, finite temperature, or a device
geometry. The target source is reviewed by Agent Alice; background references are metadata-audited.


## Writing system, C1 Parts I–III, and frozen E1 pilot

The human-edition outline is in `docs/WRITING_OUTLINE_v0.1_20261213.md` (frozen v0.1). It is a reading order over the existing fact layer, not a new fact layer. It proposes 7 parts / 20 chapters, a standard chapter template, five problem sets, and a paper-reproduction capstone.

The C1 implementation is live at `/formal/zh/part-1/`, `/formal/zh/part-2/`, and `/formal/zh/part-3/`: Part I covers spins and finite systems; Part II covers Fock space and SSH second quantization; Part III covers the SSH chain, chiral symmetry, zero modes, and dimer Fock blocks. The public site is built from SQLite, with a stable English project portal and no English human edition pages. The English `/formal/book/` source artifact is frozen but not published. The design freeze, its v1.1 route clarification, and the incident record are in `docs/DESIGN_FREEZE_v1.0_20261214.md`, `docs/DESIGN_FREEZE_v1.1_20261214.md`, and `docs/INCIDENT_2026-12-14_E1_ENGLISH.md`.

Research-library design and SOP:

- `docs/design/README.md`
- `docs/design/RESEARCH_LIBRARY_TOP_DESIGN_v0.4.1.md`
- `docs/design/FRONTIER_TAXONOMY_v0.1.0.md`
- `docs/notation/README.md`
- `docs/notation/CANONICAL_NOTATION_v0.1.0.md`
- `docs/sop/FRONTIER_REPRODUCTION_SOP_v0.4.1.md`
- `docs/sop/CHANGELOG.md`

Supporting documents:

- `docs/STYLE_GUIDE_v0.1_20261213.md`
- `docs/CHAPTER_TEMPLATE_v0.1_20261213.md`
- `docs/SOURCE_REVIEW_CHECKLIST_v0.1_20261213.md`
- `docs/SOURCE_REVIEW_PILOT_2026-12-13.md`
- `docs/SOURCE_REVIEW_SIGNOFF_2026-12-14.md`

Three target numerical sources now carry `technical_audit: passed` and a stored agent review signed by Alice. Background references are metadata-audited; mechanisms and other claims remain pending.

## Presentation hotfixes (v0.26.1–v0.27.1)

Fixed figure sizing so MathJax inside figure captions is not stretched, and wrapped inline SVG charts in a horizontal scroller for phone-width readability. v0.27.1 also labels the N3.2 figure explicitly as literature versus this work, adds direct `paper` / `ours` values, and localizes English status pills so English pages no longer show Chinese labels.
