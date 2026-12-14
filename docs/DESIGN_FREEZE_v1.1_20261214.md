# LoomSci Formal — design freeze v1.1 amendment

Date: 2026-12-14
Status: amendment to `DESIGN_FREEZE_v1.0_20261214.md`. The core invariant,
language order, and status axes in v1.0 remain unchanged.

This amendment records the C1 route set and removes a stale route-list
ambiguity from v1.0. It does not authorize an English human edition.

## 1. Current public routes

```text
/formal/                    English project portal
/formal/zh/                 C1 Chinese human edition
/formal/zh/part-1/          C1 Part I teaching layer
/formal/zh/part-2/          C1 Part II teaching layer
/formal/zh/part-3/          C1 Part III teaching layer
/formal/data/**             fact and agent data
/formal/llms.txt            agent entry
```

The C1 part routes use existing fact IDs and presentation-only editorial pages.
They do not create new theorem, claim, run, or source IDs.

## 2. Frozen non-public artifacts

`/formal/book/` and `/formal/preview/` are not part of the current public
build. The English E1 Part I pilot remains a frozen source artifact, not a
published route. It must not be expanded, migrated, renamed, or used as a
reason to change the Chinese work order.

## 3. What did not change

- one fact layer;
- C1 Chinese first;
- explicit user authorization required for any English human edition;
- separate status axes;
- no route-level parity between Chinese and future English views;
- no `confirmed` promotion by prose or navigation.

## 4. Review

Any later route or edition change still requires a written amendment and
explicit approval.
