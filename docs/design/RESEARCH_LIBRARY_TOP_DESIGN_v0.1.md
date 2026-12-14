# LoomSci Formal — research-library top design

Version: 0.1
Status: active
Last updated: 2026-12-14
Owner: project scope owner (human); execution by agent/operator
Related: `DESIGN_FREEZE_v1.0_20261214.md`, `DESIGN_FREEZE_v1.1_20261214.md`,
`SOP_CONTENT_AND_EVIDENCE_v1.0_20261214.md`

## 1. Purpose

LoomSci Formal is a database-first formal and numerical knowledge base in
condensed-matter theory and magnetism. Its long-term endpoint is a library that
can connect to frontier research:

```text
preprint -> explicit target -> independent reproduction -> review
         -> fact-layer update -> readable evidence page -> release
```

The endpoint is not "finish a textbook". Standard textbooks are the foundation
that makes frontier work checkable. The library must always retain a **minimal
readable, presentable Chinese state** so a human beginner can enter the
subject, see definitions, examples, statuses, and evidence boundaries.

## 2. Scope

In scope:

- condensed-matter theory and magnetism;
- strongly correlated systems;
- statistical physics;
- Hall-effect / topological / edge / transport questions;
- superconductivity and pairing;
- magnetic models, domain walls, and micromagnetics;
- finite-dimensional models, controlled approximations, formal statements, and
  reproducible numerical evidence.

Out of scope for the current phase:

- English human edition or new English public routes (frozen for several
  months; E1 pilot stays an unpublished source artifact);
- speculative model expansion not demanded by a selected frontier problem;
- unrelated fields, general-purpose physics encyclopedias, or a new platform
  architecture;
- treating a preprint as peer-reviewed, or treating a reproduction as
  `confirmed`.

## 3. Layers

| Layer | Content | Current role |
|---|---|---|
| L0 Fact layer | SQLite, schemas, source cards, claim/run/reproduction records, separate status axes | Source of truth |
| L1 Textbook base | 21 chapters, C1 Parts I–III, Lean baseline, existing numerical models | Minimal readable foundation |
| L2 Frontier reproduction engine | Paper intake, target lock, model/run, comparison, optional Lean, source review, database update | Next build target |
| L3 Autonomous research loop | Agent proposes and executes a reproduction, human approves scope and accepts result | Eventual endpoint |

L1 is deliberately bounded. Do not extend it merely to increase chapter count.
Extend it when a frontier reproduction needs a concept, a missing prerequisite,
or a clearer explanation for a human reader.

## 4. Human-readable minimum

Every release must preserve:

- a Chinese entry page at `/formal/zh/` with a clear starting point;
- a linear entry path into Parts I–III and the chapter directory;
- one-sentence card intros, no "why related" copy;
- reading mode by default on Chinese chapter pages, with formal details behind
  `?view=formal`;
- visible status semantics: `proved`, `passed`, `reviewed`, `quantitative`,
  and `open` are not collapsed;
- working navigation on 390, 768, and 1200 px widths;
- no English human routes, except the English project portal.

The human edition is not required to cover every future frontier result before
a result can enter the fact layer. But any new result that is presented to a
reader must state its question, model, evidence, and limits.

## 5. Research loop

The loop is defined in
`../sop/FRONTIER_REPRODUCTION_SOP_v0.1.md`.

At a high level:

```text
intake -> source card -> target -> reproduction plan -> run/compare
       -> optional formalization -> source review -> DB update
       -> C1/agent data -> release -> retrospective
```

The loop uses the existing fact-layer schemas first. A schema migration is
allowed only when a concrete pilot cannot be represented honestly without it,
and must follow the normal migration/parity gate.

## 6. Endpoint and milestones

The endpoint is measured by research capability, not page count.

### R1 — minimum closed loop

One recent condensed-matter/magnetism preprint, one explicit target, one
independent reproduction (or an honest partial/failed result), one source
review report, one database update, and one release.

### R2 — repeatable closed loop

Three frontier preprints reproduced with the same SOP, covering at least two
directions from the taxonomy (for example strongly correlated/topological
chain plus magnetism/domain wall). Each entry must preserve target, tolerance,
result, limitations, source version, and status axes.

### R3 — research-library operation

The agent can propose a paper/target, run the reproduction, record the review,
and submit a library update with human approval required only for scope,
acceptance, and exceptional status changes. The SOP is stable enough that a
new paper does not require a new architecture.

R1 is the next research milestone. R3 is the eventual endpoint; it is not a
reason to skip R1.

## 7. Roles and gates

- **Scope owner (human)**: approves the domain and accepts a reproduction as a
  library update.
- **Research operator / agent**: performs intake, target lock, computation,
  comparison, and draft update.
- **Source reviewer**: records a technical audit and an explicit agent or human
  review event with report hash. Agent review is first-class; it is never shown
  as an unqualified human review.
- **Release operator**: validates, exports, audits, releases, and backs up.

Human review is not a per-paper blocker for source review. The human scope
owner still approves whether a result should enter the public library and
whether a status change is justified.

## 8. Status semantics

No layer may collapse the independent axes:

```text
formal_status
statement_audit
source_review_status
numerical_status
reproduction_status
composition_status
evidence_status
```

Rules:

- a successful numerical run does not make a claim `proved`;
- a Lean proof does not make a claim physically `confirmed`;
- a quantitative reproduction does not automatically make a result
  `source_confirmed`;
- an agent source review is recorded with `reviewer_type=agent`, reviewer id,
  report path, and report hash;
- a preprint's version and non-peer-reviewed status must be visible in the
  source record or notes.

## 9. Metrics

Track at least:

- number of frontier reproductions (R1/R2) and their honest verdicts;
- number of targets with a deterministic run manifest;
- number of source reviews and unresolved discrepancies;
- number of library updates that changed claims/sources/runs;
- page/link/MathJax/mobile audit failures (must be zero for release);
- status-inflation incidents (target: zero).

Do not optimize for number of chapters or number of papers at the expense of
reproducibility or status honesty.

## 10. Change control

This design is versioned through `README.md` and git history. A change to the
endpoint, domain scope, language order, or human/agent gates requires a new
version and explicit scope-owner approval. Routine clarifications use a minor
version bump. Design changes are not bundled into a numerical code commit.

## 11. Current self-check reference

The pre-D0 human-readability self-check is recorded in
`../READER_SELF_CHECK_2026-12-14.md`. It confirms the minimal readable C1
state before the frontier loop is built.
