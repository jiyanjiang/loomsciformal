# loomsciformal

LoomSci Formal: a bilingual, machine-readable textbook for formal condensed
matter and magnetism.

Current stage: **F1 — English agent edition**.

- English is the canonical content language.
- The public Chinese human edition is not built yet.
- The English human edition is not built yet.
- No Lean file exists yet. Every theorem is `formal_status: unstated` and
  `statement_audit: pending`.

## Structure

```text
content/en/                 English canonical Markdown
content/en/references.json  Shared reference keys
data/en/                    Generated English agent data
scripts/build.py            Build and validation
llms.txt                    Agent navigation, English only
```

## Build

```bash
python3 scripts/build.py
```

The build:

- parses the chapter front matter and typed blocks;
- validates theorem IDs, dependencies, references, and status values;
- rejects CJK text in agent data;
- writes `data/en/index.json`;
- writes `data/en/theorems.json`;
- writes the per-chapter JSON and Markdown mirror;
- regenerates `llms.txt`.

## Agent entry points

```text
/formal/llms.txt
/formal/data/en/index.json
/formal/data/en/theorems.json
/formal/data/en/references.json
/formal/data/en/condensed-matter/spin.json
/formal/data/en/condensed-matter/spin.md
```

## Status semantics

`formal_status` describes the Lean statement/proof state, not physical
confirmation:

```text
unstated
statement_review
proof_open
proved
```

`statement_audit` is separate:

```text
pending
passed
flagged
```

A `proved` theorem must have a `lean_file`. In the current edition, no theorem
is proved.

## First chapter

`cm-spin` — Spin algebra: spin-1/2, Pauli matrices, and the two-spin
singlet/triplet.

The chapter contains six theorem statements with informal proof sketches. The
proof sketches are explanatory prose; they do not create a formal proof.
