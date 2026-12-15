# LoomSci Formal — design and SOP index

Version: 0.4.1
Status: active
Last updated: 2026-12-15
Scope: current research-library direction, taxonomy, and frontier-reproduction
SOP.

This directory is the index for the **current** top-level design and SOP
documents. It is not a second fact layer. Factual content, theorem IDs,
numerical claims, runs, sources, and statuses remain in the database and
`data/` exports.

## Active documents

| Document | Version | Status | Purpose |
|---|---:|---|---|
| `RESEARCH_LIBRARY_TOP_DESIGN_v0.4.1.md` | 0.4.1 | active | Goal, layers, notation core, research log, knowledge cards, feed, governance assumptions, endpoint |
| `DAILY_PREPRINT_TRIAGE_v0.7.0.md` | 0.7.0 | active | Daily 3-5 preprint triage, analytic/DMRG/Lean priority lanes, one-slot promotion; D0/D1/D1.1/D2/D2.1 implemented |
| `FRONTIER_TAXONOMY_v0.1.0.md` | 0.1.0 | active | Condensed-matter and magnetism intake categories |
| `../notation/README.md` | 0.1.3 | active | Mother/subsystem/fusion notation governance |
| `../notation/CANONICAL_NOTATION_v0.1.3.md` | 0.1.3 | active | Canonical notation and dimension snapshot |
| `../sop/FRONTIER_REPRODUCTION_SOP_v0.4.1.md` | 0.4.1 | active | Paper-to-library workflow including readiness gate, compute sub-gate, checkpoints, LLM review, knowledge cards, research log, fusion, UX audit |
| `../sop/CHANGELOG.md` | 0.4.1 | active | SOP change log |

Related frozen documents:

- `../DESIGN_FREEZE_v1.0_20261214.md`
- `../DESIGN_FREEZE_v1.1_20261214.md`
- `../INCIDENT_2026-12-14_E1_ENGLISH.md`
- `../SOP_CONTENT_AND_EVIDENCE_v1.0_20261214.md`
- `../SOP_RELEASE_AND_OPERATIONS_v1.0_20261214.md`
- `../READER_SELF_CHECK_2026-12-14.md`

## Versioning rules

1. A design or SOP document carries `Version`, `Status`, `Last updated`, and a
   short change note.
2. Statuses are `draft`, `active`, or `superseded`.
3. Versions use three-part SemVer (`v0.1.0`). Additive/backward-compatible
   notation changes increment the patch (`v0.1.0` → `v0.1.1`); breaking
   symbol changes increment the minor (`v0.1.x` → `v0.2.0`). A change to
   endpoint, scope, or human/agent authority creates a new document version
   and updates this index.
4. Old versions remain available through git history. Do not maintain a second
   hand-edited copy of an old version.
5. Software release versions (`v0.34.0`, ...) are separate from design/SOP
   versions (`RP-0.1`, `SOP-FR-0.1`). A software release records which design
   and SOP versions were active.
6. After every R1/R2 frontier reproduction, or after a failed reproduction that
   reveals a workflow gap, the operator must either:
   - confirm the current design/SOP still applies, or
   - open a new version with a change note.

## Design change log

| Date | Version | Change |
|---|---|---|
| 2026-12-14 | 0.1 | Initial research-library top design, taxonomy, and frontier-reproduction SOP. Textbook base is treated as a minimal readable foundation, not the endpoint. |
| 2026-12-14 | 0.2.0 | Add notation/dimension layer as core; mother/subsystem/fusion workflow; bidirectional fusion and rollback; update frontier SOP to v0.2.0. |
| 2026-12-14 | 0.2.1 | Clarify three-part SemVer for design and notation versions. |
| 2026-12-14 | 0.3.0 | Add research log, readiness/novelty gate outcomes, knowledge-card expansion from missing base knowledge, and reverse-chronological knowledge feed alongside textbook order. |
| 2026-12-15 | 0.4.0 | Add governance v0.4: 32GB compute sub-gate, checkpoint stops, LLM continuous recorded review, breadth triage, readability/archive requirements. |
| 2026-12-15 | 0.4.1 | Home knowledge-card feed: latest 6 cards, newest first, two-column desktop / one-column narrow, direct link to archive. |

## Relationship to the design freeze

The v1.1 freeze amendment controls public routes and language order. The
research-library design controls how new frontier results enter the fact layer.
Neither document authorizes an English human edition or a new public route.
