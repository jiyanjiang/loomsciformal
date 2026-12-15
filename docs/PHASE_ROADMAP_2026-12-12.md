# LoomSci Formal phase roadmap

Date: 2026-12-12

This roadmap fixes the current stopping point and separates the completed
finite-chain milestones from future work. The architecture itself remains frozen
by `FORMAL_FRAMEWORK_SPEC_v1.0_20261211.md`.

Current release node: **D3 — nightly 00:30 launchd triage scheduler and operations runbook, v0.50.0**, notation `v0.1.3`.
The formal M2b.1 node remains v0.21.1; M1 remains a frozen historical baseline.

## Milestone M1 — finite non-interacting SSH chain (baseline, frozen)

Status: complete for this pass.

Scope:

- four-site SSH chain;
- six-site SSH chain;
- unified even-length chain with `2M+2` sites;
- finite Fock space and CAR;
- second quantization and one-particle-sector equivalence;
- particle-number conservation and Fock Hermiticity;
- many-body chiral and particle-hole symmetry;
- particle-number blocks and zero modes;
- exact one-particle zero-mode dimension at `v = 0`;
- nonzero dimer spectrum `±w`;
- Fock one-particle dimer spectrum;
- two-particle dimer zero mode and local Fock block `0,w,-w,0`;
- global dimer-closed zero-mode tensor family.

Counts at M1:

```text
19 chapters
19 mechanisms
77 theorem IDs
101 Lean declarations
77 proved
77 statement_audit passed
3 allowed axioms
```

The three allowed axioms are:

```text
propext
Classical.choice
Quot.sound
```

C1 Chinese human edition and E0 agent data are live. The C1 teaching layers are
live at `/formal/zh/part-1/`, `/formal/zh/part-2/`, and `/formal/zh/part-3/`.
The public site is now generated from SQLite and contains only C1 human pages
plus the English project portal. The
English `/formal/book/` source artifact is frozen but not published.

## Milestone M2 — tensor-product many-body spectrum

Status: M2a complete, M2b.1 complete, M2b.2 not started.

### M2a — local block and zero-energy tensor sector (complete)

- complete local dimer Fock block spectrum `0,w,-w,0`;
- global `2^(M+2)` dimer-closed zero-energy tensor family;
- local energy additivity `w + (-w) = 0` on a single block.

### M2b.1 — local dimer operator decomposition (formal node, v0.21.1)

- single-particle decomposition `H(0,w) = Σ_m H_m`;
- Fock decomposition `H_F(0,w) = Σ_m secondQuantized(H_m)`;
- linearity of `secondQuantized` in finite matrix sums.

Counts at the current M2b.1 node:

```text
21 chapters
21 mechanisms
80 theorem IDs
104 Lean declarations
80 proved
80 statement_audit passed
3 allowed axioms
```

The current node is a formal/technical checkpoint. It is not a source-review
sign-off and it is not a physical-confirmation claim.

### N1 — numerical vertical slice (current node, v0.22.0)

- first numerical schema layer: model, claim, run, reproduction;
- finite SSH chain exact diagonalization;
- analytic `v = 0` spectrum and edge zero modes;
- deterministic run manifest with code commit, environment, parameters, seeds,
  convergence, output hashes, and validation;
- human page `/formal/numerics/ssh-chain-ed/` and agent JSON;
- numerical status is derived from run records, not hand-written.

This is a first vertical slice, not a general simulation platform.

N1.1 adds a Chinese numerical companion page, a separate numerical artifact,
and a reproducible bootstrap/Makefile entry point.

Counts at N1:

```text
1 numerical model
1 numerical claim
1 numerical run
1 reproduction record
```

### N2 — finite DMRG/MPS pilot (current node, v0.23.0)

- TeNPy finite-system DMRG for the open spin-1/2 Heisenberg chain;
- comparison with dense exact diagonalization for N = 6, 8, 10;
- bond-dimension stability at N = 10 with chi = 16 and 32;
- numerical claim has `formal_status: unstated`; no Lean theorem is implied;
- run manifest records SciPy, TeNPy, NumPy, commit, truncation error, and hashes.

Counts at N2:

```text
2 numerical models
2 numerical claims
2 numerical runs
2 reproduction records
```

### N1.2 — minimal numerical template (current node, v0.24.0)

- `data/facts/` language-neutral fact export;
- `data/en/feedback/index.json` unified feedback index;
- `ssh-chain-ed` natural-language narrative;
- inline SVG spectrum figure;
- code section with GitHub permalinks;
- one claim-level feedback target shared by English and Chinese pages;
- the same template is now applied to `heisenberg-dmrg`.

### N2.1 — source adapter and Table I reproduction (current node, v0.25.0)

- source schema and source adapter;
- source card for Wojtkiewicz and Skolasiński (2014), arXiv:1410.5322;
- Table I reference values for open-chain Heisenberg energies at N=6,8,10;
- numerical reproduction record comparing run energies to the paper table;
- source review: Agent Alice reviewed the target table on 2026-12-14.

### N3.1 — reduced-unit 1D LLG domain wall (v0.26.0)

- exchange + easy-axis anisotropy only;
- fixed boundary spins, explicit RK4 LLG;
- analytic wall `Delta = 1`, `sigma = 4`;
- mesh and time-step convergence;
- no demagnetization, finite temperature, SI material parameters, or paper
  reproduction.

### N3.2 — SI-unit Co domain-wall paper-table reproduction (v0.27.1)

- source card for Moreno et al. (2016), DOI `10.1103/PhysRevB.94.104433`;
- SI exchange stiffness `A` and anisotropy density `K = 0.53e6 J/m3`;
- six T = 0 K HCP Co Bloch-wall widths from Table II, covering three
  parameter sets and the in-plane / c-axis directions;
- the N3.1 RK4 kernel is rescaled by `Delta = sqrt(A/K)`;
- maximum relative error below 0.8% against the table values; mesh and
  time-step convergence checks;
- the paper table is reproduced through its analytic Bloch-wall relation, not
  through a full atomistic or finite-element simulation;
- no demagnetization, saturation magnetization, finite temperature, or device
  geometry.

Counts at N3.2:

```text
4 numerical models
4 numerical claims
4 numerical runs
4 reproduction records
2 source cards
```

The target source is `reviewed` by Agent Alice; background references are
metadata-audited. Numerical agreement
and `reproduction_status: quantitative` are not `confirmed`.

### E1.1 — Part I reading-edition pilot (current node, v0.28.0)

- frozen writing outline and chapter template;
- style guide and source-review checklist;
- English reading mode for the first three chapters;
- `/formal/book/` Part I reader;
- Problem Set 1 (analytic, numerical, formal, source-boundary);
- Lab 1 exact diagonalization of the dimer and triangle;
- two-source technical audit pilot (Wojtkiewicz 2014; Moreno 2016); agent
  source review was added in C1.4;
- no new theorem, numerical claim, or source-review status promotion.

### C1.1 — Part I teaching layer (v0.29.0)

- C1 Chinese overview at `/formal/zh/part-1/`;
- 习题集 1 and 实验 1 in Chinese;
- Chinese-first design freeze and incident record;
- English `/formal/book/` frozen as a derivative pilot, not expanded;
- no new fact IDs, claims, runs, or status promotions.

### C1.2 — SQLite cutover, C1-only site, project portal (v0.30.0)

- fact database import/export parity;
- Chinese pages render from SQLite;
- English human pages removed from the public build;
- `/formal/` is an English project portal with Chinese edition available and
  English edition marked under construction;
- Chinese chapter navigation: Continue + 3–6 related cards;
- no English human edition content published.

### C1.3 — Part II Fock space / SSH (v0.31.0)

- C1 Part II reader at `/formal/zh/part-2/`;
- 习题集 2 and 实验 2;
- Fock-space teaching lab: occupation basis, CAR, SSH Fock one-particle sector;
- Chinese navigation cards for Part II chapters;
- source-review sign-off packet prepared and signed by Agent Alice for the two
target sources; mechanisms remain pending.

### C1.4 — Agent-first source review (v0.32.0)

- append-only source review events;
- Alice (agent) reviewed the two target sources;
- `Reviewed by Agent Alice` is rendered with target and report hash;
- claim-level source review is aggregated from target sources;
- background references are metadata-audited, not blockers;
- human review remains optional governance.

### C1.5 — Part III SSH chain, symmetry, zero modes, dimer decomposition (v0.33.0)

- C1 Part III reader at `/formal/zh/part-3/`;
- 15 SSH chapters grouped into three sections;
- 习题集 3 and 实验 3;
- `numerics/ssh_chain_lab/spectrum.py` teaching lab, not a numerical claim;
- Part II chapter cards show `第二部分`; resource pages return to the correct part;
- Part III chapter cards show `第三部分`;
- no new fact IDs, claims, runs, or status promotions;
- mechanism source review remains `pending`.

### D0 — Research-library top design and SOP v0.1 (v0.34.0)

- `docs/design/RESEARCH_LIBRARY_TOP_DESIGN_v0.1.md`;
- `docs/design/FRONTIER_TAXONOMY_v0.1.0.md`;
- `docs/sop/FRONTIER_REPRODUCTION_SOP_v0.1.md`;
- `docs/design/README.md` and `docs/sop/CHANGELOG.md` version rules;
- human-reader minimum self-check in `docs/READER_SELF_CHECK_2026-12-14.md`;
- endpoint defined as R1/R2/R3 frontier reproduction loop, not textbook completion;
- no new fact IDs, claims, runs, source cards, or English human pages.

### M0 — Notation and dimension system v0.1.0 (v0.35.0)

- `library/notation/mother/versions/v0.1.0.json` immutable seed;
- mother registry with symbol identity, kind, SI dimension vector, unit
  conventions, aliases, status, provenance;
- `scripts/notation.py` validate/show/diff/impact/check;
- notation subsystem and fusion templates;
- `docs/notation/` governance, canonical snapshot, changelog, and M0 audit;
- first migration: `N` remains number of sites/modes; total particle-number
  operator becomes `\hat N`;
- top design and frontier SOP updated to v0.2 with M/S/F model;
- no new fact claims, runs, sources, or English human pages.

### R1a.2/R1a.3 — five-paper PDF intake and local notation subsystems (v0.36.0)

- five PDFs downloaded sequentially from arXiv IDs and validated;
- each paper has a local subsystem `S_i` under `library/notation/subsystems/`;
- each paper has an impact-only notation fusion report under
  `library/notation/fusions/`;
- PDF-confirmed target locks recorded in
  `docs/research/R1A_2_3_INTAKE_2026-12-14.md`;
- notation mother unchanged at `v0.1.0`; no fusion applied yet;
- recommended R1 paper remains `2608.11021`.

### R1b — arXiv:2608.11021 inhomogeneous SSH zero-mode reproduction (v0.37.0)

- `numerics/inhomogeneous_ssh/` exact lattice zero-mode scaling run;
- primary target reproduced: log-log exponent `0.503303889` vs `1/2`, abs error `0.003303889`;
- max `|H psi|` residual `3.03e-17`;
- notation mother fused `v0.1.0 -> v0.1.1`; new symbols and `v,w` profile meaning;
- source card `parez-2026-inhomogeneous-ssh`, claim
  `claim-inhomogeneous-ssh-zero-mode-scaling`, run and reproduction added;
- Agent Alice source review passed; claim `source_review_status: reviewed`,
  `evidence_status: open`, `formal_status: unstated`;
- new C1 numeric page at `/formal/zh/numerics/inhomogeneous-ssh-zero-mode/`.

### K0 — knowledge cards, chronological feed, and readiness gate (v0.38.0)

- research-library design/SOP updated to v0.3.0 with research log, knowledge
  cards, readiness-gate outcomes, and chronological feed;
- K0 readiness gate for `2612.09703`: initial `defer_for_base`, then three
  standard cards created (`bosonic-bdg`, `berry-curvature-chern-number`,
  `magnon-topological-bands`), post-card decision `footnote`;
- migration `0007_knowledge_cards.sql`, importer/exporter, fact DB reader, and
  three knowledge cards with Chinese presentation overlays;
- Chinese home page shows a reverse-chronological knowledge-card feed beside
  the textbook-style chapter directory;
- `2612.09703` R2a reproduction is allowed as the next bounded step but not yet
  executed; no claim status changed.

### R2a — arXiv:2612.09703 dice-lattice magnon Chern reproduction (v0.39.0)

- `numerics/dice_magnon/` six-mode bosonic BdG + Berry curvature Eq. (10) +
  periodic momentum-mesh Chern integration;
- primary target reproduced: `(C1,C2,C3) = (2,-3,1)` at `J=0`,
  `(K,Gamma,Gamma')/E0 = (0,0.8570,-0.5153)`, `hbar=8`; N=48 raw tuple
  `(2.000046, -3.000083, 1.000037)`, max error `8.29e-5`; FHS cross-check exact;
  direct/global gaps and middle bandwidth match paper diagnostics;
- notation mother fused `v0.1.1 -> v0.1.2`; additive domain-disambiguated
  symbols for Kitaev/off-diagonal exchanges, Zeeman energy, E0, momentum,
  Chern number, provisional temperature;
- source card `li-2026-dice-magnon`, claim
  `claim-dice-magnon-chern-numbers`, run `dice-magnon-9d0fc6a41e41`,
  reproduction `rep-dice-magnon-chern-numbers`;
- Agent Alice source review passed; claim `source_review_status: reviewed`,
  `evidence_status: open`, `formal_status: unstated`; final gate `footnote`;
- new C1 numeric page at `/formal/zh/numerics/dice-magnon-chern-numbers/`.

### R3a — arXiv:2611.37172 driven-PXP Floquet partial reproduction (v0.40.0)

- K1 standard cards created (`floquet-unitary-quasienergy`,
  `pxp-constrained-hilbert-space`, `bdi-chiral-symmetry-spectral-pairing`,
  `floquet-chiral-imbalance`) and feed updated;
- `numerics/pxp_floquet/` constructs the constrained PXP chain symmetry sector
  k1=0, I=+1 at L=32 and verifies exact `D=77436`, `nu0=342`, `nu_pi=0`, and
  closed-form `theta0^BDI=0.008807415`;
- matrix-free Chebyshev/Lanczos attempt at observed `theta0^data=0.008952`
  did not converge locally; this is recorded as an open partial target, not
  fabricated;
- notation mother fused `v0.1.2 -> v0.1.3` with `U_F`, `T_drive`, `D`,
  `nu_0/nu_pi`, and provisional `W`;
- source card `roy-2026-floquet`, claim `claim-pxp-floquet-chiral-imbalance`,
  run `pxp-floquet-0f4d9611591b`, reproduction
  `rep-pxp-floquet-chiral-imbalance`;
- Agent Alice source review passed; claim `source_review_status: reviewed`,
  `reproduction_status: partial`, `evidence_status: open`, `formal_status: unstated`;
- new C1 numeric page at `/formal/zh/numerics/pxp-floquet-chiral-imbalance/`.

### R4a-1 — arXiv:2611.25051 spin-1 Kitaev chiral-index count (v0.41.0)

- K2 cards created (`spin-one-kitaev-chain`,
  `bond-charge-sector-decomposition`, `chiral-zero-mode-counting`,
  `quantum-many-body-scars-fsa`) and post-card gate moved to `footnote`
  candidate;
- `numerics/spin1_kitaev/` exact transfer-matrix enumeration for L=4..16
  reproduces `sum_w |Delta_w|=(2^(L+1)+1)/3=J_{L+1}`, sector dimensions sum to
  `3^L`, and `max |Delta_w|=2`;
- run `spin1-kitaev-fa277046cfdf`; source card `sharma-2026-spin1-kitaev`;
  claim `claim-spin1-kitaev-zero-mode-count`; reproduction
  `rep-spin1-kitaev-zero-mode-count`;
- Agent Alice source review passed; `reproduction_status: quantitative`,
  `evidence_status: open`;
- bounded checkpoint stops before scars/FSA and weak-disorder ED saturation;
- new C1 numeric page at `/formal/zh/numerics/spin1-kitaev-zero-mode-count/`.

### UI + governance — two-column archive, readability, and governance v0.4.0 (v0.43.0)

- Chinese home knowledge-card feed remains a single-column list, limited to latest 5 cards, with links to the full archive from both feed and auxiliary navigation;
- C1 archive at `/formal/zh/knowledge-cards/` uses two columns on desktop and one column on narrow screens, 30 cards per page, with pagination;
- governance specs bumped to design/SOP v0.4.0: 32GB compute-feasibility sub-gate, mandatory checkpoints, continuous recorded LLM review, breadth triage cadence, reproduced-vs-source-reported separation, paper-error status, and human readability/navigation audit;
- no fact-layer claims or evidence statuses changed.

### UI — two-column home feed (latest 6), archive, daily triage design (v0.44.0)

- home knowledge-card feed now shows latest 6 cards, newest first, in a two-column desktop grid (one column on narrow screens), with direct link to `/formal/zh/knowledge-cards/`;
- design/SOP governance v0.4.1 aligns the home-feed layout requirement;
- draft design `docs/design/DAILY_PREPRINT_TRIAGE_v0.1.0.md` specifies the daily 3-5 preprint reading/triage pipeline, interaction contract, digest and stop rules;
- no fact-layer claims or evidence statuses changed.

### D0 — daily preprint triage script and first batch (v0.45.0)

- `scripts/daily_triage.py` selects 3-5 unseen local arXiv records, scores
  analytic / small-DMRG / Lean lanes, and writes batch JSON, per-card JSON and
  daily Markdown digest;
- first batch `triage-2026-12-15-01` and digest `docs/research/triage/2026-12-15.md`
  created (metadata/abstract-only D0; no reproduction launched);
- `scripts/run_daily_triage.sh` and `ops/launchd/com.loomsci.daily-triage.plist`
  prepared for an optional daily 00:30 run (not auto-loaded);
- design `DAILY_PREPRINT_TRIAGE_v0.3.0.md` marks D0 implemented; D1/D2 pending.

### D1 — C1 daily digest page and home link (v0.46.0)

- new `/formal/zh/digest/` page renders latest batch `triage-2026-12-15-01`
  with 5 cards, top-pick badge, lane/32GB/gate/deep-read fields, arXiv links,
  and explicit "triage is not reproduction" warning;
- home auxiliary navigation links to `/formal/zh/digest/`;
- route `/formal/zh/digest/` added; 68 pages, 1001 internal references, 0 broken;
- no fact-layer claim/source/run/reproduction added;
- checkpoint recorded in `docs/research/D1_DAILY_DIGEST_CHECKPOINT_2026-12-15.md`;
  D2 feedback and D3 scheduler loading remain paused.

### D1.1 — Chinese translation overlay for daily digest (v0.47.0)

- five `content/zh/triage/<arxiv_id>.zh.json` overlays provide Chinese title,
  one-sentence problem and abstract clue for batch `triage-2026-12-15-01`;
- digest page shows Chinese first, original English title retained, translation
  status `agent-draft` shown, missing translation falls back explicitly;
- no batch/card fact changes and no claim/source/run/reproduction added;
- checkpoint `docs/research/D1_1_TRANSLATION_CHECKPOINT_2026-12-15.md` pauses
  before D2/D3.

### D2 — triage feedback and single-slot reproduction queue (v0.48.0)

- `library/triage/feedback.json` and `scripts/triage_feedback.py` record
  `keep / defer / skip / promote_to_reproduction`, queue completion and status;
- WIP=1 invariant enforced for the reproduction queue; no automatic
  reproduction or claim creation;
- digest page shows per-card user feedback and queue summary; initial feedback
  is empty (no fabricated user action);
- checkpoint `docs/research/D2_FEEDBACK_CHECKPOINT_2026-12-15.md` pauses
  before D3.

### D2.1 — public privacy cleanup and homepage digest link (v0.49.0)

- digest page label changed to `本地可行性`; no `32GB`/`MBP` in public C1 pages;
- homepage adds a dedicated `每日文献初筛` section and button, plus reading
  guide callout link;
- digest page clarifies it shows only the latest batch, not all literature or
  all knowledge cards; links to knowledge-card archive;
- test asserts digest page has no `32GB`; D3 remains paused.

### D3 — nightly 00:30 launchd triage scheduler and operations runbook (current node, v0.50.0)

- launchd service `com.loomsci.daily-triage` installed/loaded with Hour=0
  Minute=30 trigger;
- wrapper lock, dry-run, `var/logs/last_run.json` and log rotation support;
- operations runbook at `docs/ops/DAILY_TRIAGE_OPERATIONS_v0.1.0.md`;
- checkpoint `docs/research/D3_SCHEDULER_CHECKPOINT_2026-12-15.md`.

### P0 — database-first fact layer (started, not cut over)

- SQLite schema and migration runner;
- `scripts/fact_db.py` init/validate/status/backup/snapshot/restore-test;
- `db/migrations/0001_init.sql`;
- design and SOPs in `LOOMSCI_BLUEPRINT_v1.0_20261214.md`,
  `DATABASE_ARCHITECTURE_v1.0_20261214.md`,
  `SOP_CONTENT_AND_EVIDENCE_v1.0_20261214.md`,
  `SOP_RELEASE_AND_OPERATIONS_v1.0_20261214.md`;
- importer, exporter, parity gate, and renderer cutover remain future work.

### M2b.2 — global product states and energy additivity (remaining)

Targets:

1. define many-body product states with arbitrary local dimer occupations;
2. prove the full `±w` cross-dimer tensor decomposition;
3. prove global energy additivity for all local blocks;
4. prove that the global `v = 0` Fock spectrum is generated by local dimer
   blocks and edge zero modes;
5. if desired, formalize the exact zero-mode dimension, not only the
   `2^(M+2)` lower-dimensional family.

Entry condition: explicit decision to continue M2b.2 before moving to
interacting or longer-range models.

## Milestone M3 — beyond the non-interacting finite chain

Status: future work, not started.

Possible directions:

- XY model and Jordan-Wigner mapping;
- interacting Hubbard/Heisenberg chains;
- periodic boundaries and bulk-boundary correspondence;
- thermodynamic-limit statements;
- source review and physical confirmation beyond `statement_audit`.

These require new scope decisions and are not implied by the current releases.

## Review gates

The following are release blockers for any claim of physical confirmation:

- `source_review_status: pending` for all mechanisms until their target sources
  have stored review events; the three target numerical sources are reviewed by
  Agent Alice;
- `proved` remains distinct from `confirmed`;
- `statement_audit`, `source_review_status`, `numerical_status`,
  `composition_status`, and `evidence_status` remain separate fields;
- no thermodynamic-limit or bulk-boundary claim is made from finite-chain
  results.

## Current stop rule

R3a is the current release node. R1 and R2a are complete; R3a for `2611.37172`
is a partial reproduction: exact sector counts and closed-form BDI gap are
verified, while the dense chiral-block observed quasienergy gap remains open.
Do not promote this partial result to a full reproduction or physical
confirmation. The R4 candidate refresh on 2026-12-15 selects `2611.25051`
(spin-1 Kitaev chain zero modes/scars) under the 32GB gate with
`defer_for_base`; K2 standard knowledge cards must be created and the gate
re-run before R4a. A continuation of R3a's dense chiral-block edge target, or
any new model/numerical method/English human surface, requires an explicit
scope decision.

C1 textbook base remains frozen at the minimal readable state. Notation is an
open, versioned mother subsystem; no symbol is frozen merely because v0.1.0
exists. Mechanism source review remains `pending`; `proved`, numerical
`passed`, reproduction `quantitative`, and agent `reviewed` must not be
promoted to `confirmed`.
