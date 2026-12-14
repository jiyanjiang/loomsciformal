# LoomSci Formal — content and evidence SOP v1.0

Date: 2026-12-14
Scope: fact entry, Lean mapping, numerical evidence, source review, Chinese
edition, feedback.

## 1. Roles

- **Author/editor**: owns the fact and Chinese prose.
- **Formal reviewer**: owns Lean declarations, statement audit, axiom audit.
- **Numerical reviewer**: owns model, run, reproduction, and output hashes.
- **Source reviewer**: owns an agent or human source-review event with explicit reviewer type and report hash.
- **Release operator**: owns database snapshot, build, publish, and rollback.
- **Contributor**: uses GitHub issues, discussions, and pull requests.

One person may hold several roles in the current phase, but the roles and
status axes remain separate.

## 2. Golden rules

1. One fact exists once.
2. IDs are never reused or translated.
3. Chinese text is a translation view, not a second fact.
4. `proved` is not `confirmed`.
5. `passed` is not `confirmed`.
6. `quantitative` is not `source_confirmed`.
7. A source review requires a stored review event from an agent or human; the reviewer type is explicit.
8. Exported JSON/TXT is not edited by hand.
9. No English human edition without explicit authorization.
10. Every numerical figure names literature and computed values.

## 3. Adding or changing a chapter

### 3.1 Database-first path

1. Create or update the `chapters` record.
2. Add `chapter_sections`.
3. Add `definitions`.
4. Add `theorems`.
5. Add `lean_declarations`.
6. Add `source_refs`.
7. Add `translations` for Chinese fields.
8. Add a `routes` row for the Chinese chapter page.
9. Validate, export, render, and audit.

### 3.2 Required content

- what the chapter asks;
- learning objectives;
- prerequisites;
- physical or mathematical picture;
- definitions;
- theorems with assumptions;
- exercises;
- what the chapter does not claim.

### 3.3 Definition of done

- all IDs resolve;
- theorem assumptions are explicit;
- Chinese translation covers every required field;
- no raw `$` or MathJax errors;
- links resolve;
- source review status is honest;
- page passes 390/768/1200 audit.

## 4. Adding or changing a theorem

1. Write the natural-language statement.
2. List assumptions and dependencies.
3. Add or update the Lean declaration.
4. Run `scripts/check_lean.py`.
5. Verify:
   - `formal_status`;
   - `statement_audit`;
   - no `sorry`, `admit`, or `native_decide`;
   - only allowed axioms.
6. Add source refs.
7. Update the Chinese translation.
8. Do not mark `proved` until the kernel accepts the declaration.

If the statement changes after a proof, the proof is invalid until rebuilt and
re-audited.

## 5. Adding or changing a mechanism

1. Add the mechanism record.
2. Add objects and fields.
3. Add laws and map each law to Lean declarations.
4. Add composition edges.
5. Add source refs.
6. Keep these statuses separate:
   - source review;
   - numerical status;
   - composition status;
   - evidence status.
7. Add Chinese mechanism text as translations.

## 6. Adding numerical evidence

### 6.1 Model and claim

1. Create a numerical model with:
   - degrees of freedom;
   - boundary conditions;
   - parameters;
   - approximations;
   - source refs.
2. Create a claim with:
   - observable;
   - regime;
   - formal refs;
   - limitations;
   - result columns.
3. Do not create a Lean theorem unless a separate formal task exists.

### 6.2 Run

1. Add a deterministic run entrypoint.
2. Write a manifest with:
   - code commit;
   - environment and dependency hash;
   - parameters;
   - seeds;
   - convergence;
   - validation;
   - output hashes.
3. Store outputs under content-addressed paths.
4. Run the numerical tests.
5. Never hand-edit a run output after hashing.

### 6.3 Reproduction

1. State the target exactly: table, figure, equation, or analytic result.
2. Record the source card.
3. Record the tolerance before comparing.
4. State what is not reproduced.
5. Use `quantitative` only when the stated metric passes.
6. Do not promote to `source_confirmed` from agent source review alone; `source_confirmed` is a reproduction-status decision, not a synonym for `reviewed`.

### 6.4 Figure contract

Every numerical figure must include:

- literature value marker;
- computed value marker;
- direct labels;
- units;
- a “how to read” sentence;
- a note if markers are offset for visibility;
- a statement that a guide line is not a fit.

## 7. Source review SOP

### 7.1 Technical audit

The technical auditor checks:

- metadata;
- DOI/arXiv record;
- target table/figure/equation;
- values and units;
- comparison metric and tolerance;
- what is and is not reproduced;
- license and redistribution boundary.

Record:

```json
{
  "technical_audit": {
    "status": "passed",
    "date": "YYYY-MM-DD",
    "target": "Table I",
    "reviewer": "technical audit, not human sign-off",
    "notes": "..."
  }
}
```

### 7.2 Agent or human sign-off

A reviewer event may be `agent` or `human`. It records:

- reviewer type;
- reviewer id or name;
- agent runtime, if applicable;
- date;
- source version;
- target page/table/figure;
- unresolved discrepancy;
- final `review_status`;
- report path and report SHA-256.

An agent review is a first-class review. It is always rendered with the
reviewer type and id, for example `Reviewed by Agent Alice`. It is never
rendered as an unqualified human review.

Never let a script set `review_status: reviewed` without a stored review event
and report hash.

## 8. Chinese edition SOP

- Chinese is the first human reading edition.
- Write Chinese as primary human prose, not as a word-for-word translation of
  English UI labels.
- Keep IDs and status fields unchanged.
- Chinese pages default to reading mode.
- Formal details are available through `?view=formal`.
- The Chinese edition is generated from the fact database plus translations.
- Do not create a separate Chinese fact set.

## 9. Feedback SOP

### Issues

Use issues for:

- factual corrections;
- broken links;
- formula rendering;
- reproduction failures;
- source metadata errors;
- accessibility problems.

### Discussions

Use discussions for:

- open questions;
- method debate;
- source requests;
- numerical reproduction discussion;
- general project direction.

### Triage

1. Label the issue.
2. Identify the affected `claim_id`, `chapter_id`, or `theorem_id`.
3. Link the issue to the fact.
4. If the issue changes a fact, update the database and re-export.
5. Close only after verification.

Feedback IDs must be stable and shared between Chinese and any future English
view.

### Git contribution flow

External contributors use:

1. issue or discussion first for non-trivial changes;
2. fork and branch;
3. a focused pull request;
4. CI verification;
5. maintainer review;
6. merge and release.

A pull request must not:

- change status axes without evidence;
- add unapproved English human pages;
- edit generated JSON/TXT/HTML by hand;
- mix schema migration and unrelated content changes;
- promote source review without a stored review event and report hash.

## 10. Database-first editorial path

Once the database cutover passes parity:

1. edit the database, not exported JSON;
2. run `fact_db.py validate`;
3. export agent JSON/TXT;
4. render Chinese pages;
5. run `scripts/verify.sh`;
6. snapshot and release.

Before cutover, the same rules apply to the legacy JSON/Markdown seed; the
database remains the target contract.

## 11. Change control

- Chinese content and Chinese pages: routine.
- English human content: frozen unless explicitly authorized.
- URL changes: require a written v1.1 decision.
- Schema changes: require a migration and validation.
- New factor technology: separate architecture task.
- No page cleanup or route rename inside a content task.

## 12. Release evidence

Before release, attach or record:

- database snapshot checksum;
- build manifest;
- theorem/Lean counts;
- numerical run counts;
- source review status counts;
- link audit;
- responsive audit;
- MathJax audit;
- release artifact hashes.
