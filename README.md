# loomsciformal

LoomSci Formal: a bilingual, machine-readable textbook for formal condensed
matter and magnetism.

Current stage: **Phase 2a — Lean toolchain and empty project**.

- English is the canonical content language.
- The public Chinese human edition is not built yet.
- The English human edition is not built yet.
- Lean 4.12.0 toolchain is installed locally.
- `lean/` contains an empty `LoomSciPhys` package with a smoke test.
- No physics theorem is proved yet. Every theorem remains
  `formal_status: unstated` and `statement_audit: pending`.
- `cm-spin` now has a typed mechanism card with interfaces, domains, laws,
  composition edges, and source hashes.

## Structure

```text
content/en/condensed-matter/ English canonical Markdown
content/en/mechanisms/       Typed mechanism cards (English)
content/en/references.json   Shared reference keys
data/en/                     Generated English agent data
lean/                        Lean 4.12 package (LoomSciPhys)
data/en/mechanisms/          Per-mechanism JSON
scripts/build.py             Build and validation
llms.txt                     Agent navigation, English only
```

## Build

Content/agent data:

```bash
python3 scripts/build.py
```

Lean skeleton:

```bash
cd lean
~/.elan/bin/lake build
```

The build:

- parses the chapter front matter and typed blocks;
- validates theorem IDs, dependencies, references, and status values;
- rejects CJK text in agent data;
- validates mechanism objects, laws, domains, statuses, and composition edges;
- writes `data/en/index.json`;
- writes `data/en/theorems.json`;
- writes `data/en/mechanisms.json`;
- writes `data/en/mechanisms/<mechanism_id>.json`;
- writes the per-chapter JSON and Markdown mirror;
- regenerates `llms.txt`.

## Agent entry points

```text
/formal/llms.txt
/formal/data/en/index.json
/formal/data/en/theorems.json
/formal/data/en/mechanisms.json
/formal/data/en/mechanisms/cm-spin.json
/formal/data/en/references.json
/formal/data/en/condensed-matter/spin.json
/formal/data/en/condensed-matter/spin.md
```

## Lean package

```text
lean/
  lean-toolchain        leanprover/lean4:v4.12.0
  lakefile.lean         package «loomsci-phys»
  LoomSciPhys.lean      library root
  LoomSciPhys/Spin.lean smoke test and future spin definitions
```

No Mathlib dependency is installed yet. Do not run a source build of Mathlib.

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

Mechanism statuses are also separate:

```text
source_review_status: pending | reviewed | flagged
numerical_status:    not_run | passed | failed | not_applicable
composition_status:  none | candidate | typed | verified
evidence_status:     open | partial | supported | confirmed
```

A `proved` theorem must have a `lean_file`. In the current edition, no theorem
is proved.

## First chapter

`cm-spin` — Spin algebra: spin-1/2, Pauli matrices, and the two-spin
singlet/triplet.

The chapter contains six theorem statements with informal proof sketches. The
proof sketches are explanatory prose; they do not create a formal proof.

The mechanism card records:

- objects and their fields/domains;
- parameters and chapter-level conditions;
- six laws with source/domain/Lean target/status;
- no composition edges yet;
- SHA-256 hashes of the chapter, mechanism card, and references.
