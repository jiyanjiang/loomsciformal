# LoomSci Formal — frontier reproduction SOP

Version: 0.4.1
Status: active
Last updated: 2026-12-15
Scope: R1/R2 reproduction of a recent condensed-matter or magnetism preprint
and update of the fact layer.

Related documents:

- `../design/RESEARCH_LIBRARY_TOP_DESIGN_v0.4.0.md`
- `../design/FRONTIER_TAXONOMY_v0.1.0.md`
- `../notation/README.md`
- `../SOP_CONTENT_AND_EVIDENCE_v1.0_20261214.md`
- `../SOP_RELEASE_AND_OPERATIONS_v1.0_20261214.md`

## 1. Roles

- **Scope owner (human)**: approves the paper/target and accepts the result.
- **Research operator (agent)**: intake, target lock, model/code/run,
  comparison, and draft update.
- **Source reviewer**: technical audit plus explicit agent or human review
  event. Agent review is first-class and may be run at any time; it must
  identify reviewer type/id/runtime/scope and report hash. Recorded review is
  the requirement, not a separate per-paper human sign-off.
- **Release operator**: validates, builds, audits, releases, snapshots, and
  backs up.

## 2. Stage 0 — Intake and scope gate

Input: one candidate preprint in condensed-matter theory or magnetism.

Required:

1. record arXiv ID, version, date, primary category, tags, license, and
   preprint status;
2. state why the paper is in scope for the current taxonomy;
3. state one candidate target (table, figure, number, equation, or formal
   statement);
4. state whether existing fact IDs/models cover it or one bounded extension
   is needed;
5. run the **novelty / base-readiness gate** and record a preliminary decision:

```text
library_entry / footnote / knowledge_card / defer_for_base / exercise_only
```

6. list missing standard knowledge cards required to understand or check the
   target. Missing cards are existing knowledge not yet organized into the
   library; creating them is a valid, natural expansion path.

Gate: scope owner accepts the candidate, target, and preliminary class. No
public library update is made yet. Even an `exercise_only` reproduction may
be logged later in the research log, but it is not promoted into the main
knowledge feed.

### 2.1 Batch breadth and triage

Candidate refresh can process roughly 3-5 preprints per day in a batch. For
each candidate record only a lightweight triage and gate outcome:

```text
candidate -> gate outcome -> research log note
```

Most candidates should remain `exercise_only`, `defer_for_base`, or no-entry
research-log records. Only gate-passing candidates proceed to source cards,
knowledge cards, reproduction, or public pages. Breadth accumulates in the
log; do not inflate the public fact layer merely to show volume.

## 3. Stage 1 — Source card and local notation subsystem

Create or update a source card in the existing source layer. At the same time,
create a local notation subsystem `S_i` for this paper only. It records the
paper symbols, meanings, dimensions, units, equation locations, and provisional
mappings to the mother system. Do not edit the mother system yet.

For a preprint:

- exact title, authors, year, arXiv/DOI/URL;
- version and retrieval date;
- license/redistribution boundary;
- `source_type` or notes that clearly identify it as a preprint;
- no claim of peer review;
- no `reviewed` status without a review event.

If a new field is necessary, record it in `notes` first. A schema migration is
a separate decision, not part of the first pilot by default.

## 4. Stage 2 — Target specification

Write one target record before running any calculation:

```text
source:
version:
target:            table / figure / equation / numeric value / theorem
observable:
parameters:
units/conventions:
comparison metric:
tolerance:
expected evidence: numeric / formal / both
what is not reproduced:
```

The target must be small enough to compare unambiguously. Do not change the
tolerance after seeing the computed value.

## 5. Stage 3 — Model and reproduction plan

Record:

- model/equation and degrees of freedom;
- boundary conditions and parameter regime;
- assumptions and approximations;
- code entrypoint and environment;
- deterministic seed if stochastic;
- convergence or finite-size checks;
- output paths and hashes;
- whether the target is a numerical reproduction, a formal statement, or both.

Use an existing model if possible. If a small extension is needed, keep it
local to the selected target and document why it is required.

## 5.2 Stage 3.2 — Compute-feasibility sub-gate and stop checkpoint

Before a production run, record the local compute profile (currently a 32GB
MacBook Pro) and split the target into sub-targets. For each sub-target record:

- matrix/basis dimensions and sparsity;
- whether it needs a dense or iterative edge spectrum;
- expected memory and runtime;
- solver/library and tolerance;
- checkpoint stop condition (max iterations, wall/CPU budget, memory cap);
- what happens if the sub-target is unresolved (`partial` / `open target`).

The readiness gate must include sub-target feasibility, not only nominal
problem size. If a matrix-free or iterative solver does not converge within
the declared checkpoint, stop, record `not_resolved`/`partial`, and never
substitute an unconverged Ritz value for a result. A later dedicated task may
reopen the target only with a new bounded scope and resource plan.

## 5.1 Stage 3.5 — Knowledge cards from readiness gaps

If the reproduction requires a standard concept, definition, model, method, or
convention that is not yet in the library:

1. record it in the paper subsystem as a missing knowledge card;
2. create the card from standard textbook/review sources, not from the
   preprint's private notation;
3. set its `entered_at` timestamp when it enters the library;
4. attach canonical notation refs and a textbook anchor;
5. validate that it is generic knowledge, not a paper-specific result;
6. update the textbook layer and the reverse-chronological knowledge feed in
   the same change.

A knowledge card created at this point is a natural library expansion. It is
not a license to add paper-specific claims or to inflate the fact layer.
The feed is derived from cards ordered by `entered_at` descending; textbook
order remains the primary reading path.

## 6. Stage 4 — Run and compare

1. Run the deterministic entrypoint.
2. Store the manifest, output values, code commit, environment, and hashes.
3. Compare against the target using the pre-declared metric and tolerance.
4. Record one verdict:

| Verdict | Meaning |
|---|---|
| `reproduced` | target matched within tolerance; evidence boundary recorded |
| `partial` | some values/claims matched, others missing or outside tolerance |
| `flagged` | mismatch or unresolved discrepancy |
| `not_reproduced` | attempt failed or target not reproducible with available information |

A negative result is a valid library update if it is recorded honestly. Never
discard a bad result to preserve a success narrative.

## 7. Stage 5 — Optional formalization

A Lean statement is added only when:

- the mathematical statement is clear and finite/usable;
- it is worth the proof cost;
- the status can be kept honest.

If not formalized, keep `formal_status: unstated` or the existing value. Do
not write `proved` without kernel check and statement audit. Do not block a
numerical R1 result solely on Lean.

## 8. Stage 6 — Source review

1. Run a technical audit of metadata, target, values, units, tolerance, and
   scope.
2. Record a review event with:
   - reviewer type (`agent` or `human`);
   - reviewer id;
   - agent runtime if applicable;
   - review scope (`target`, `method`, `background`);
   - decision (`passed`, `flagged`, `pending`);
   - target and notes;
   - report path and SHA-256.
3. Render agent review as `Reviewed by Agent ...`, never as an unqualified
   human review.
4. For a preprint, state clearly that peer review is not assumed.
5. **LLM review is continuous and record-driven.** Run review whenever useful;
   store the resulting event with report hash. Human high-frequency reading
   and expert steering are valuable, but no separate human sign-off is required
   for ordinary source review. External independent validation is deferred
   until the library has months of use and external readers.

## 9. Stage 7 — Notation fusion, research log, and fact-layer update

Before writing new facts or reader-facing pages, compare `S_i` with the
current mother system `M`:

```text
S_i symbol -> alias / compose / add / modify / no_change
```

Fusion is bidirectional: the mother system may absorb a new symbol or
convention, and the local subsystem may be renamed or simplified to match the
mother system. Produce:

- a fusion record with `from_mother_version`, `subsystem_version`, and
  `to_mother_version`;
- an impact report for every `modify` (affected chapters, mechanisms, claims,
  overlays, derived data);
- a migration commit for old content if a symbol changes;
- a rollback path.

Do not write a paper-specific symbol into reader-facing pages. After fusion,
write the fact-layer update:

Use existing tables first:

- source card / reference;
- research log entry for every reproduction (including `exercise_only`);
- knowledge cards created from missing prerequisites, with `entered_at`;
- model (if new), claim (only for library/footnote-relevant results);
- run and outputs;
- reproduction and comparison values;
- source review event;
- Chinese editorial/evidence update when the result is shown to readers.

The research log is a lower-visibility record, not the main information feed.
It preserves what was attempted, the verdict, and why a result was or was not
promoted. Only `library_entry` and `footnote` results go into the main
knowledge-base/footnote layer; knowledge cards enter the textbook and the
chronological feed.

Rules:

- distinguish locally reproduced values from source-reported values;
- record `paper_error_status`: `none_found`, `suspected`, or `confirmed`,
  with evidence; failing to reproduce a target is not evidence of paper error;
- record unresolved sub-targets explicitly as `not_resolved` / `partial`;
- claim-level `source_review_status` is aggregated from target sources only;
- background references do not block a claim;
- preserve independent axes;
- do not promote `confirmed` or `source_confirmed` by prose;
- if a schema change is unavoidable, stop and propose it separately with
  migration, validation, export parity, and rollback.

## 10. Stage 8 — Build, audit, release

Run the normal release gate:

```bash
python3 scripts/fact_db.py validate
python3 scripts/fact_db.py export --out dist/fact_layer
python3 scripts/build_public.py --db var/fact_layer.sqlite --out dist/formal --clean
scripts/verify.sh
```

Then run the human-page audit:

- no broken internal links;
- no raw `$` or MathJax error;
- 390 / 768 / 1200 px with no horizontal overflow;
- no unauthorized English human routes;
- status axes remain separate.

Create binary backup and SQL snapshot; publish release and site only after all
gates pass. Record the design/SOP versions used in the release note or manifest.

### 10.1 Human readability and navigation audit

For any public C1 page or navigation change, verify:

- the main reading surfaces are easy to find from `/formal/zh/`;
- the knowledge-card home feed shows the latest six cards, newest first, in two
  columns on desktop (one column on narrow screens), and links clearly to the
  full archive;
- the archive is paginated at 30 cards per page, two-column on desktop and one
  column on narrow screens, with prev/next navigation;
- links and counts match the database and build;
- the page does not force horizontal scrolling at 390 / 768 / 1200 px.

## 11. Stage 9 — Retrospective and SOP update

After each R1/R2 reproduction, write a short retrospective:

- target and verdict;
- what was easy/hard;
- missing capabilities;
- source-review issues;
- whether design or SOP needs a change;
- whether a compute sub-target failed, was left `partial`, or hit a stop
  checkpoint, and what changed in the gate as a result.

If the workflow changes, bump the design/SOP version and update
`../design/README.md` and `../sop/CHANGELOG.md`. Do not silently edit the
current SOP. The retrospective must also record whether the reproduction
created any knowledge card, whether that card changed the textbook/feed, and
what the final gate decision (research-log-only, footnote, library entry) was.

## 12. R1 definition of done

R1 is complete only when all are true:

- [ ] one recent preprint source card exists;
- [ ] a local notation subsystem exists and a fusion record maps it to the mother system;
- [ ] the readiness/novelty gate and missing-knowledge-card list are recorded;
- [ ] one target is specified before comparison;
- [ ] knowledge cards created from missing prerequisites have `entered_at` and textbook/feed anchors;
- [ ] a deterministic run or formal statement exists;
- [ ] a result verdict is recorded honestly;
- [ ] source review event exists with report hash;
- [ ] the research log records the reproduction even if it is not a main entry;
- [ ] library/footnote updates and knowledge-card feed entries are applied where justified;
- [ ] human-readable C1 evidence is present or updated if exposed;
- [ ] full verify and human-page audit pass;
- [ ] release and backup are recorded when a release is part of the task;
- [ ] retrospective updates or explicitly confirms the SOP version.

## 13. Stop rules

Stop and return to the scope owner if:

- the target requires a new architecture or unrelated domain;
- the paper needs a schema change before any honest record can be made;
- a notation modification cannot be expressed without breaking old symbols or without a rollback path;
- a result would require claiming `confirmed` to look successful;
- the work would add an English human surface;
- the target cannot be bounded to one claim/table/figure in this iteration;
- the declared checkpoint/time/memory/iteration budget is reached without a
  reliable result — stop and record `partial` / `not_resolved`;
- a sub-target requires dense/edge spectrum resolution beyond the declared
  local compute profile.
