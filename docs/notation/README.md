# LoomSci Formal — notation and dimension system

Version: 0.1.1
Status: active
Last updated: 2026-12-14

The notation and dimension layer is the core semantic/type system of the
library. It is not a style appendix and not a closed whitelist.

## Three objects

```text
mother system M       current canonical notation and dimension state
subsystem S_i         local notation for one paper / one reproduction
fusion F_i            S_i -> M and M -> S_i, producing M' and S_i'
```

Fusion can change both sides:

- the mother system may absorb a new symbol, alias, definition, or convention;
- the subsystem may be renamed, simplified, or corrected to use canonical
  symbols;
- an existing symbol may only be changed through an explicit migration.

A paper is considered learned only when its reproduction is recorded honestly
and its notation fusion has completed.

## Files

```text
library/notation/
  mother/versions/v0.1.1.json
  mother/current.json
  mother/events.jsonl
  subsystems/_template.json
  fusions/_template.json
  papers/<arxiv_id>.json            # added during R1a.3 / R1b
```

Documentation:

- `CANONICAL_NOTATION_v0.1.1.md` — human-readable snapshot;
- `CHANGELOG.md` — notation version history;
- `papers/<arxiv_id>.json` — paper-local maps (created during fusion);
- `AUDIT_v0.1.0_2026-12-14.md` — M0 audit of the existing 21 chapters.

## Evolution rules

1. Paper intake creates a local subsystem first; it does not edit the mother
   system.
2. Compare subsystem symbols against the mother system:
   `alias / compose / add / modify / no_change`.
3. New symbols enter as `provisional`; promotion to `active` requires use in the
   library and review.
4. Modification is the critical path: impact report, migration of old content,
   new immutable version, event log, rollback path.
5. Deprecated symbols remain in history with `superseded_by`.
6. Reader-facing pages use canonical notation only; paper notation stays in the
   paper map.
7. Every version is immutable; `current.json` points to the active version.

## Dimensions

Dimension vectors use the SI base basis:

```text
[M, L, T, I, Θ, N]
```

Natural-unit conventions (`\hbar = 1`, `a = 1`) are explicit conventions, not
absence of dimensions. A derivation or equation is valid only when the two
sides have matching dimensions and the symbols have compatible kinds.
