# Phase 0 + Phase 1 self-check

Date: 2026-12-10  
Scope: mechanism cards and English agent edition for `cm-spin`

## Delivered

- `content/en/mechanisms/cm-spin.json`
- `data/en/mechanisms.json`
- `data/en/mechanisms/cm-spin.json`
- `data/en/mechanism-schema.json`
- updated `data/en/schema.json`
- updated `data/en/condensed-matter/spin.json`
- updated `scripts/build.py`
- updated `tests/test_agent_data.py`

## Mechanism card

`cm-spin` now records:

- 9 objects with fields and domains;
- parameters (`hbar=1`, `spin=1/2`);
- chapter-level conditions;
- 6 laws with source/destination objects, domains, assumptions, dependencies,
  source refs, formal status, statement audit, and Lean target;
- outputs;
- empty composition edges;
- separate statuses:
  - `source_review_status: pending`
  - `numerical_status: not_run`
  - `composition_status: none`
  - `evidence_status: open`;
- SHA-256 hashes for the chapter, mechanism card, and references.

## Status

```text
formal_status: unstated
statement_audit: pending
lean_file: null
```

No Lean file exists. No theorem is marked proved.

## Build

```bash
python3 scripts/build.py
```

Result:

```text
chapters: 1
mechanisms: 1
theorems: 6
formal_status: ['unstated']
statement_audit: ['pending']
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Result:

```text
8 tests OK
```

Covered:

- no CJK in agent data;
- chapter/theorem counts;
- unique IDs;
- theorem/law ID match;
- every law has valid source/destination objects, assumptions, source refs,
  formal status, and statement audit;
- source review / numerical / composition / evidence statuses are separate;
- composition edges are empty (no fake edge to the dimer);
- SHA-256 hashes match the source files;
- `llms.txt` includes mechanisms.

## Next

Phase 2: `LoomSciPhys/Spin.lean` definitions and statements.

Do not add the `cm-heisenberg-dimer` edge until the dimer chapter exists.
