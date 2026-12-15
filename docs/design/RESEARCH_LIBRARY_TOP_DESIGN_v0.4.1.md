# LoomSci Formal — research-library top design

Version: 0.4.1
Status: active
Last updated: 2026-12-15
Owner: project scope owner (human); execution by agent/operator
Related: `DESIGN_FREEZE_v1.0_20261214.md`, `DESIGN_FREEZE_v1.1_20261214.md`,
`SOP_CONTENT_AND_EVIDENCE_v1.0_20261214.md`, `../notation/README.md`,
`../sop/FRONTIER_REPRODUCTION_SOP_v0.4.0.md`

## 1. Purpose

LoomSci Formal is a database-first formal and numerical knowledge base in
condensed-matter theory and magnetism. Its long-term endpoint is a library that
can connect to frontier research:

```text
preprint -> readiness/novelty gate -> explicit target
         -> (build missing knowledge cards if needed)
         -> independent reproduction -> review -> notation fusion
         -> research log / footnote / library entry -> feed + evidence page -> release
```

The endpoint is not "finish a textbook". Standard textbooks are the foundation
that makes frontier work checkable. The library must always retain a **minimal
readable, presentable Chinese state** so a human beginner can enter the
subject, see definitions, examples, statuses, and evidence boundaries.

A second presentation is equally important: **knowledge cards ordered by the
time they entered the library** form a chronological learning feed. Textbook
order and reverse-chronological intake are complementary views of the same
fact layer. The feed records what the library just learned; the textbook
records how the subject is organized.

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
| L0 Notation & dimension layer | Mother notation registry, dimension vectors, per-paper subsystems, fusion events | Core semantic and physical-type system |
| L1 Fact layer | SQLite, schemas, source cards, claim/run/reproduction records, separate status axes | Source of truth for facts |
| L2 Textbook base | 21 chapters, C1 Parts I–III, Lean baseline, existing numerical models | Minimal readable foundation, textbook order |
| L2b Knowledge cards & feed | Standard definitions/methods/models cards with `entered_at`; two-column desktop home feed (latest 6, one-column on narrow screens) and paginated archive (30/page, two-column desktop / one-column narrow screens) | Natural expansion from readiness gaps; human learning stream |
| L3 Frontier reproduction engine | Gate, paper intake, target lock, model/run, comparison, optional Lean, source review, notation fusion, research log / library update | Next build target |
| L4 Autonomous research loop | Agent proposes and executes a reproduction, human approves scope and accepts result | Eventual endpoint |

The notation layer is not a style appendix. It carries symbol identity,
physical meaning, kind, dimensions, units, conventions, provenance, and
version. Equations and derivations are valid only when symbol types and
dimensions match. See `../notation/README.md`.

The textbook layer is deliberately bounded. Do not extend it merely to
increase chapter count. Extend it when a frontier reproduction needs a concept,
a missing prerequisite, or a clearer explanation for a human reader.

## 3.0.1 Reproduction log, knowledge cards, and the feed

Not every reproduction belongs in the main knowledge base. Every reproduction
attempt is still recorded in a **research log** at the appropriate low-visibility
place in the database/research records. The research log is not the main
information surface and is not required to appear in the public textbook.

Gate outcomes are:

```text
library_entry       main knowledge entry; reproduce + review + update library
footnote            small result / boundary check; add as a footnote/source note
knowledge_card       reproduction revealed a missing standard concept; create card(s)
defer_for_base      important, but prerequisite base is missing; build cards first
exercise_only       routine application; record in research log only
```

When a selected reproduction reveals a missing standard concept, method, or
definition, that is a **natural time to create a knowledge card**. The card is
not paper-specific: it states established knowledge from standard sources,
with canonical notation and dimensions, and is added to the textbook layer and
the chronological feed. Creating these cards is how the library expands while
staying connected to real human needs.

Knowledge cards carry at least:

```text
card_id
title
kind              definition / model / method / theorem / convention
summary
domain
notation_refs
source_refs
textbook_anchor
entered_at         ISO timestamp when the card entered the library
status
```

The **feed** is the same card set ordered by `entered_at` descending (newest
knowledge first). The textbook is the same knowledge organized by chapter and
prerequisite. Both are derived presentation views; neither creates new facts.
The feed is a first-class human learning entry, not a news feed and not a
replacement for the textbook.

The C1 home page shows the latest six cards, newest first, in a two-column
grid on desktop that collapses to one column on narrow screens, with a clear
link to the full archive at `/formal/zh/knowledge-cards/`. The archive uses the
same two-column desktop / one-column narrow layout, 30 cards per page. Navigation to the archive is present both in the
home feed and in the home auxiliary-page grid. Human readability and
findability are product requirements, not cosmetic extras.

## 3.1 Notation mother system, subsystems, and fusion

The notation process has three objects:

```text
mother system M       canonical notation and dimension state of the library
subsystem S_i         local notation for one paper / one reproduction
fusion F_i            S_i -> M, producing M' (and possibly revising S_i)
```

Fusion is bidirectional: the mother system may absorb a new symbol or
convention, while the local subsystem may be renamed, simplified, or corrected
to match the canonical system. A paper is treated as learned only when its
reproduction is recorded honestly and the notation fusion has completed.
A paper may still be reproduced and logged even when it is not promoted to a
knowledge-base footnote or main entry; the log preserves that work without
making it primary information.

Rules:

- new symbols may enter as `provisional`; promotion to `active` requires use
  in the library and review;
- changing an existing symbol requires an impact report, migration of old
  pages, a new notation version, and a rollback path;
- deprecated symbols are retained with `superseded_by`;
- paper-specific symbols live in `papers/<arxiv_id>.json` and do not leak into
  reader-facing prose;
- every notation version is immutable and recorded in `events.jsonl`.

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
`../sop/FRONTIER_REPRODUCTION_SOP_v0.3.0.md`.

At a high level:

```text
intake -> readiness/novelty gate -> source card -> local notation subsystem S_i
       -> target -> (knowledge cards for missing standard concepts)
       -> reproduction plan -> run/compare -> optional formalization
       -> source review -> notation fusion F_i
       -> research log / footnote / library update -> knowledge-card feed
       -> C1/agent data -> release -> retrospective
```

The loop uses the existing fact-layer schemas first. A schema migration is
allowed only when a concrete pilot cannot be represented honestly without it,
and must follow the normal migration/parity gate.

## 6. Endpoint and milestones

The endpoint is measured by research capability, not page count or feed length.
The feed is a learning/presentation view of cards that have actually entered
the library; it does not inflate the fact layer.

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

## 7.1 Governance and operating assumptions (v0.4.0)

1. **Local compute profile.** The primary machine is a 32GB MacBook Pro. Gate
   and checkpoint decisions must consider sub-target solver complexity, memory,
   and spectral resolution, not only nominal problem size. A target that needs
   a dense edge spectrum or a long unresolved iterative solve must be split,
   deferred, or recorded as partial/open.
2. **LLM-assisted review is first-class and continuous.** An LLM can review at
   any time; what matters is that the review event is stored with reviewer
   type/id/runtime, scope, target, checklist, decision, report path, and
   SHA-256. Never render an agent review as an unqualified human review.
3. **Human role is high-frequency use and expert steering.** A frequent human
   reader/user supplies expert perspective through selection, interaction, and
   acceptance; it is not necessary to require a separate human sign-off
   ceremony for every source. External independent validation is deferred for
   months, not a current release blocker.
4. **Breadth is a long-term accumulation.** Candidate triage may run at a
   cadence of roughly 3-5 preprints/day. Most candidates should stay in the
   research log or gate outcomes; only justified work enters the library.
5. **Partial and unresolved outcomes are first-class records.** Keep
   `reproduced`, `partial`, `flagged`, and `not_resolved` distinct. Separate
   source-reported values from locally reproduced values and record
   `paper_error_status` without overclaiming.
6. **Readability and interaction are part of quality.** Every public change
   must keep the main content easy to find, single-column where reading is
   linear, with clear archive/navigation links and responsive behavior on
   narrow screens.
7. **Stage checkpoints are mandatory.** A bounded task must declare its stop
   condition (scope, iterations, memory, or time). When the condition is hit,
   record the checkpoint result and stop instead of continuing open-ended.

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

- every fact/derived page records the notation version used at render time;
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
endpoint, domain scope, language order, human/agent gates, or notation
architecture requires a new version and explicit scope-owner approval. Routine
clarifications use a minor version bump. Design changes are not bundled into a
numerical code commit. Notation changes use their own immutable snapshots and
fusion records, independent of software release tags.

## 11. Current self-check reference

The pre-D0 human-readability self-check is recorded in
`../READER_SELF_CHECK_2026-12-14.md`. It confirms the minimal readable C1
state before the frontier loop is built.
