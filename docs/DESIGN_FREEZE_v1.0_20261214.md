# LoomSci Formal — design freeze v1.0

Date: 2026-12-14
Status: frozen. This document controls ad-hoc language, edition, and route
decisions until a deliberate v1.1 amendment is approved.

This is an addendum to `FORMAL_FRAMEWORK_SPEC_v1.0_20261211.md`. It does not
rewrite the frozen framework; it removes ambiguity that caused the E1 English
pilot incident.

## 1. The invariant

There is one fact layer.

```text
fact layer
  language-neutral IDs
  English technical canonical
  theorem/claim/run/source statuses
```

The fact layer is the only source of truth. No human reading view may create a
new fact, theorem ID, claim ID, run ID, source ID, or status.

## 2. Human views

```text
fact layer
  ├── C1 Chinese view   /formal/zh/      first human view
  └── E1 English view   derivative       may lag or be partial
```

Rules:

- C1 Chinese is the first human view because the author/reader is a native
  Chinese speaker. This is a comprehension and feedback choice, not an
  ontological priority.
- E1 English is a derivative human view. It may be partial.
- English technical canonical in the fact layer does not make the English human
  edition primary.
- There is no page-level parity requirement between zh and en.
- Both views must resolve to the same fact IDs and status axes.
- A teaching page may exist in only one view while it is being drafted, but it
  must not create new facts.

## 3. Work order

- New human-facing teaching content is written in C1 Chinese first.
- English derivative content is produced only after the Chinese version is
  stable, or when the user explicitly requests an English derivative.
- The current English E1 Part I pilot is frozen as an artifact. It is not
  expanded, migrated, renamed, or used as a reason to change the Chinese work
  order.

## 4. URL freeze

Current canonical routes:

```text
/formal/                 language relay
/formal/zh/              C1 Chinese human edition
/formal/zh/part-1/       C1 Part I teaching layer (new)
/formal/book/            E1 English derivative pilot, frozen as-is
/formal/preview/         E0 English full preview
/formal/data/**          fact and agent data
/formal/llms.txt         agent entry
```

Frozen rules:

- Do not add `/formal/en/` in this phase.
- Do not move or rewrite `/formal/book/` in this phase.
- Do not refactor `/formal/preview/` in this phase.
- Do not change existing URLs for symmetry.
- If a future E1 route is needed, decide it in a written v1.1 amendment.

## 5. Status axes

These remain separate:

```text
formal_status
statement_audit
source_review_status
numerical_status
reproduction_status
composition_status
evidence_status
```

No language view, figure, or prose may promote:

- `proved` to `confirmed`;
- `passed` to `confirmed`;
- `quantitative` to `source_confirmed`;
- `technical_audit: passed` to `reviewed` without a stored review event and
  report hash.

## 6. Change control

- Routine Chinese content: allowed.
- Chinese navigation and teaching pages: allowed if they use existing IDs.
- English content: frozen unless the user explicitly requests a change.
- URL changes: require a written v1.1 proposal and explicit approval.
- New numerical claims, new source cards, or new formal status: require the
  normal evidence pipeline.
- No architecture change may be bundled into a content task.

## 7. Relationship to the E1 incident

See `INCIDENT_2026-12-14_E1_ENGLISH.md`.

The incident is contained by:

1. freezing the English pilot as-is;
2. stopping English expansion;
3. writing the Chinese Part I teaching layer;
4. requiring explicit approval for future English or route changes.

## 8. Review

This freeze is intentionally short. If a future task appears to require an
exception, stop and write the exception before changing code or URLs.
