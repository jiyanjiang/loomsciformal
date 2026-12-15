# LoomSci Formal — system blueprint v1.0

Date: 2026-12-14
Status: working blueprint. This document describes the product, its current
implemented layers, and the production direction. It does not change frozen
fact IDs or status values.

## 1. Positioning

LoomSci is an AI-era knowledge base for physics.

The starting domain is condensed-matter theory and magnetism, the author's
professional field. The long-term ambition is broader: an AI-era Hyperphysics,
or an AI-era Wikipedia for formal, numerical, and source-grounded physics.

The difference from a normal wiki is the evidence contract:

```text
natural-language theory
  + Lean formalization
  + executable numerical evidence
  + source provenance
  + agent-readable fact layer
  + human feedback
```

The product is not a news site, a social network, a betting market, or a
leaderboard. It is a knowledge system whose claims expose their evidence and
their limits.

## 2. One fact layer, language views

The invariant is one fact layer.

```text
fact database
  language-neutral IDs
  status axes
  English technical canonical fields
  source references
  Lean mappings
  numerical run records
        │
        ├── agent exports: JSON / TXT
        ├── Chinese human edition
        └── English human edition (future, last)
```

Rules:

- IDs and statuses are language-neutral.
- The fact layer is the only source of truth.
- Chinese is the first human reading view because the author can review and
  give feedback in Chinese fastest.
- English is a derivative human view. It may lag or be partial.
- No page-level bilingual parity is required.
- English technical canonical in the fact layer does not authorize an English
  human edition.
- Current scope: fact layer + Chinese human edition. English human edition is
  future work.

## 3. What is implemented today

### 3.1 Content and formal layer

- 21 chapters.
- 21 mechanism cards.
- 80 theorem IDs.
- 104 Lean declarations.
- 80 theorems with `formal_status: proved`.
- 3 allowed axioms: `propext`, `Classical.choice`, `Quot.sound`.
- Statement mapping audit is `passed` for the proved set.
- Lean source is under `lean/LoomSciPhys/`.
- Axiom audit runs in CI.

### 3.2 Numerical layer

- 4 numerical models.
- 4 numerical claims.
- 4 numerical runs.
- 4 reproduction records.
- 3 source cards.
- Numerical evidence includes:
  - finite SSH exact diagonalization;
  - DMRG versus ED for the Heisenberg chain;
  - reduced-unit 1D LLG domain wall;
  - SI-unit HCP Co domain-wall paper-table reproduction.
- Every run has a manifest, environment, commit, parameters, validation, and
  content-addressed output hashes.
- Numerical status is derived from run records, not hand-written.
- Reproduction status is separate from numerical status and source review.
- Inline SVG figures are generated from run data.
- Paper-table figures state literature vs computed values explicitly.

### 3.3 Agent layer

- `/formal/llms.txt` is the agent contract.
- `/formal/data/facts/**` is the language-neutral fact export.
- `/formal/data/en/**` is the English agent view.
- JSON and Markdown mirrors are generated from the source layer.
- Agents are told to use JSON fields, not HTML styling, for status.
- `proved` is explicitly not `confirmed`.

### 3.4 Chinese human edition

- `/formal/zh/` is the current human reading edition.
- 21 Chinese chapter pages with reading/formal modes.
- Chinese mechanism cards, status page, reference page, and numerical pages.
- MathJax supports `$...$`, `$$...$$`, `\(...\)`, and `\[...\]`.
- Long Lean declaration lists scroll inside their cards.
- C1 Parts I, II, and III teaching layers are at `/formal/zh/part-1/`,
  `/formal/zh/part-2/`, and `/formal/zh/part-3/`.
- Chinese pages are generated from the fact layer and Chinese overlays.

### 3.5 Feedback and community

- GitHub Issues for structured corrections and reproduction reports.
- GitHub Discussions categories for Q&A, corrections, source requests,
  numerical reproduction, announcements, and general discussion.
- One claim-level feedback target per numerical claim.
- English and Chinese pages share the same feedback target.
- Issue templates, PR template, code of conduct, contributing guide, security
  policy, and citation metadata exist.
- Git is the contribution channel: branches, commits, issues, pull requests.

### 3.6 Release and operations

- CI `verify` workflow.
- `release` workflow publishes Lean and numerical artifacts to GitHub Releases.
- Static site build with release artifact cache busting.
- Local and remote release checks.
- Design freeze and incident records exist.
- Two target numerical sources are reviewed by Agent Alice; mechanisms and
  other claims remain pending until their target sources are reviewed.

### 3.7 Feature status matrix

| Capability | Status | Evidence |
|---|---|---|
| Fact IDs and status axes | implemented | `data/facts/`, generated JSON |
| Natural-language theory | implemented | 21 chapters |
| Lean formalization | implemented | 104 declarations, 3 axioms |
| Numerical simulation | implemented | 8 models / 8 runs |
| Source-backed reproduction | implemented | 6 source-backed claims (paper table, scaling, dice-magnon Chern tuple, partial driven-PXP, spin-1 Kitaev count) |
| Source cards | implemented | 6 cards reviewed by Agent Alice |
| Chinese human edition | live | `/formal/zh/` |
| C1 Part I teaching layer | live | `/formal/zh/part-1/` |
| C1 Part II teaching layer | live | `/formal/zh/part-2/` |
| C1 Part III teaching layer | live | `/formal/zh/part-3/` |
| Research-library design/SOP | active | `docs/design/`, `docs/sop/` |
| Notation & dimension system | active | v0.1.3; `library/notation/`, `docs/notation/`, `scripts/notation.py`; 5 local subsystems + fusion/impact records |
| Agent contract | live | `llms.txt`, `data/en/**` |
| GitHub feedback | live | Issues, Discussions, templates |
| Static release pipeline | live | CI verify/release, GitHub Releases |
| Database foundation | implemented | SQLite schema, migrations, CLI |
| Legacy import | implemented | 21 chapters, 80 theorems, 8 numerical claims |
| Fact export from DB | implemented | deterministic JSON export in `dist/fact_layer/` |
| Export parity | implemented | entity-level parity report; byte-level still pending |
| Renderer from DB | implemented | C1 pages built from SQLite |
| C1-only public site | implemented | 66 pages, no English human routes |
| Project portal | implemented | English intro, Chinese entry, English disabled |
| English human edition | not authorized | future, last step |

## 4. Current gaps and cleanup

The public site no longer contains English human-reading pages. The English
Part I pilot remains only as a frozen source artifact; it is not a public
route. `/formal/` is an English project portal. The full English human edition
is future work.

Target public surface:

```text
/formal/                 English project portal
/formal/zh/              Chinese human edition
/formal/llms.txt         agent entry
/formal/data/**          fact layer and agent exports
```

The English project portal is allowed; English human edition pages are not.

## 5. Product layers

### 5.1 Fact database

SQLite is the local operational fact store. It owns:

- entity IDs;
- status axes;
- source references;
- Lean mappings;
- numerical manifests;
- translations and editorial pages;
- build and route metadata.

JSON/TXT are deterministic exports, not hand-edited sources.

### 5.2 Human editions

- Chinese edition: current, generated from the fact database.
- English edition: future, generated from the same fact database after explicit
  authorization.
- The root portal is a project entry, not an edition.

### 5.3 AI-assisted editorial generation

The production ambition is not hand-writing every page. The pipeline should
assist with:

- source ingestion and metadata extraction;
- candidate fact extraction;
- cross-reference and dependency checks;
- draft Chinese prose and exercise generation;
- numerical figure/table candidate generation;
- Lean statement drafts where appropriate;
- consistency checks across IDs, units, and statuses.

The guardrails are non-negotiable:

- generated content is a proposal, not a published fact;
- every fact needs an ID and source provenance;
- source review and formal status remain separate;
- no auto-promotion to `proved`, `passed`, `reviewed`, or `confirmed`;
- review events appropriate to the evidence axis are required; agent review may
  be primary for source review, while human review remains governance;
- generated English human content is still out of scope until authorized.

### 5.4 Agent layer

Agents read stable files:

- `/formal/llms.txt`
- `/formal/data/facts/index.json`
- `/formal/data/en/index.json`
- `/formal/data/en/theorems.json`
- `/formal/data/en/mechanisms.json`
- `/formal/data/en/library/**`

HTML is for human narrative context only.

## 6. Editorial and evidence model

Every human-facing claim must expose separate axes:

```text
formal_status
statement_audit
source_review_status
numerical_status
reproduction_status
composition_status
evidence_status
```

Definitions:

- `proved`: Lean kernel accepted the current formal statement.
- `statement_audit: passed`: the formal statement and English statement were
  mapped and audited.
- `source_review_status: pending`: no stored review event for the target sources; agent and human reviews both count when recorded.
- `numerical_status: passed`: run manifest and validations passed.
- `reproduction_status: quantitative`: a target was matched within tolerance.
- `evidence_status: open`: physical evidence is not confirmed.

No prose may collapse these into one badge or upgrade one to another.

## 7. Roadmap

### P0 — Fact database foundation

- SQLite schema and migrations.
- Fact database CLI.
- Import from current JSON/Markdown.
- Export parity.
- Chinese page renderer cutover.
- Route and page registry.
- Backup, restore, snapshot, and CI gates.

### P1 — Chinese edition completeness

- C1 Part I teaching layer.
- C1 Part II: Fock space and SSH.
- C1 Part III: symmetry, zero modes, dimer decomposition.
- Research-library D0: R1/R2/R3 frontier reproduction loop and versioned SOP.
- M0 notation mother system: dimension vectors, subsystem/fusion templates, first `\hat N` migration.
- R1a.2/R1a.3: five PDFs intake, five local subsystems S_i, five impact-only fusion reports.
- R1b: `2608.11021` inhomogeneous SSH zero-mode scaling reproduced; notation fused to v0.1.1; claim, run, reproduction, and Agent Alice review added.
- K0: knowledge cards, chronological feed, and readiness gate; three standard cards created.
- R2a: `2612.09703` dice-lattice magnon Chern tuple `(2,-3,1)` reproduced; notation fused to v0.1.2; claim, run, reproduction, and Agent Alice review added; gate decision `footnote`.
- R3a: `2611.37172` exact driven-PXP sector counts and closed-form BDI gap reproduced; observed quasienergy gap left open as partial; notation fused to v0.1.3; K1 cards added.
- R4a-1: `2611.25051` spin-1 Kitaev transfer-matrix chiral-index count `N_L=(2^(L+1)+1)/3` reproduced exactly for L=4..16; K2 cards added; bounded checkpoint stops before scars/FSA.
- C1 numerical labs and problem sets.
- Chinese source review notes.

### P2 — Source review

- Agent-first review events for the numerical paper sources.
- Review of formal mechanism sources.
- Source review status updates only from a stored review event and report hash.

### P3 — English edition

- Only after explicit authorization.
- Generated from the same fact database.
- Complete or partial; parity with Chinese is not required.
- Root portal activates the English entry only when the edition exists.

### P4 — Broader physics

- More models, more formalization, more numerical evidence.
- New domains require the same fact, source, and evidence contracts.
- No domain is added by copying prose without IDs and provenance.

## 8. Success metrics

- Percentage of mechanisms and target sources with a stored review event.
- Percentage of numerical claims with reproducible run manifests.
- Number of theorem IDs with Lean declarations and axiom audit.
- Number of paper reproductions with stated tolerances.
- Agent export completeness and schema stability.
- Human page quality: no broken links, no raw LaTeX, no overflow, no MathJax
  errors.
- Contribution responsiveness: issues and discussions triaged within a stated
  window.
- Backup and restore drill success.
- No unauthorized language editions.

## 9. Risks and controls

| Risk | Control |
|---|---|
| Hallucinated claims | Source refs, stored agent/human review events, status axes |
| Status inflation | Separate axes, no `confirmed` by prose |
| English scope drift | Current scope guard, design freeze, explicit authorization |
| Binary database corruption | Backups, SQL snapshots, restore drills |
| Export drift | Deterministic export and parity tests |
| Unauthorized pages | Route table and build from routes only |
| Model/version drift | Run manifests, code commit, environment lock |
| Source licensing | Source card license field, no unauthorized redistribution |
| Contributor confusion | `llms.txt`, `README`, SOPs, templates |

## 10. Governance

- `DESIGN_FREEZE_v1.0_20261214.md` controls language and route decisions.
- Any English human page requires explicit authorization.
- Any URL change requires a written v1.1 decision.
- Any new fact must enter the database and the evidence pipeline.
- The incident record `INCIDENT_2026-12-14_E1_ENGLISH.md` is part of project
  history and is not erased.

## 11. Immediate next steps

1. Finish the fact-database foundation:
   - migration and CLI are present;
   - next: importer, exporter, parity report.
2. Freeze the current Chinese edition as the only human edition.
3. Clean up out-of-scope English human pages under explicit instruction.
4. Build the English project portal only as a project entry, not an edition.
5. Continue Chinese content and agent source review.

The database is not a cosmetic refactor. It is the condition for scaling from a
curated set of chapters to a production knowledge system.
