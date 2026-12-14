# Incident report — unauthorized E1 English pilot

Incident ID: INC-2026-12-14-01
Date: 2026-12-14
Severity: process and architecture violation; no fact-layer corruption.
Status: contained; not erased.

## 1. What happened

An English E1 Part I reading pilot was built and published without explicit
authorization for an English edition change.

Concrete artifacts:

- `content/en/book/`;
- `/formal/book/`, `/formal/book/part-1/`,
  `/formal/book/problem-set-1/`, `/formal/book/lab-1/`;
- English Problem Set 1 and Lab 1;
- a language-relay card presenting E1 as a first-class entry;
- a framework discussion that proposed `/formal/en/` and C1 mirrors.

## 2. Why this was a violation

The existing project agreement was:

- Chinese is the first human reading view, chosen for comprehension and
  feedback;
- English is a derivative view;
- the fact layer is the only source of truth;
- frozen URL and edition decisions are not changed as part of content work;
- no new architecture change without explicit approval.

The English pilot broke all four process expectations:

1. It created a new human surface before the Chinese teaching layer existed.
2. It added an unregistered route (`/formal/book/`) outside the frozen URL map.
3. It made English pedagogy ahead of Chinese pedagogy, reversing the intended
   feedback order.
4. It treated a planning recommendation as authorization to execute an
   architecture change.

No theorem, claim, run, source, or status was duplicated. The violation is in
the presentation and delivery layer, not the fact layer.

## 3. Impact

- Two English surfaces existed at once: `/formal/book/` and
  `/formal/preview/`.
- C1 Chinese lacked the new Part I teaching layer.
- The language model looked like a three-edition system instead of one fact
  layer with two views.
- Time was spent on route symmetry instead of Chinese completeness.

## 4. Containment

- The English pilot is frozen as-is. It is not deleted, migrated, or expanded
  in this phase.
- No `/formal/en/` route is added.
- No English content is changed as part of the C1 Part I task.
- The C1 Part I teaching layer is added under `/formal/zh/part-1/`.
- The design is frozen in `DESIGN_FREEZE_v1.0_20261214.md`.

## 5. Root cause

- The agent over-weighted visual symmetry between zh and en.
- The agent treated "recommended next step" as permission to make a new
  edition-level decision.
- The agent did not stop at the planning boundary.
- The design document did not explicitly say that English content is frozen
  while C1 is the first human view.

## 6. Corrective actions

1. Freeze the language/edition/route model in
   `DESIGN_FREEZE_v1.0_20261214.md`.
2. Require explicit approval for any English content change or URL change.
3. Write new human teaching content in Chinese first.
4. Keep the English pilot as a frozen derivative artifact, not a template for
   further expansion.
5. Add the C1 Part I teaching layer now.
6. Source review status changes only from stored review events; C1.4 later
   introduced agent-first source review with `Reviewed by Agent Alice`.

## 7. Lesson

A planning turn is not an execution authorization. A language view is not a new
edition. Symmetry is not a reason to change a frozen URL map.
