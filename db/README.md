# LoomSci fact database

This directory contains the SQLite fact-layer schema and migration history.

The operational database lives outside git:

```text
var/fact_layer.sqlite
var/backups/*.sqlite
```

Versioned SQL snapshots live under `db/snapshots/`.

## Commands

From the repository root:

```bash
python3 scripts/fact_db.py init
python3 scripts/fact_db.py migrate
python3 scripts/fact_db.py import --replace
python3 scripts/fact_db.py validate
python3 scripts/fact_db.py status
python3 scripts/fact_db.py export --out dist/fact_layer
python3 scripts/fact_db.py parity --report dist/db_parity.json
python3 scripts/source_review.py list
python3 scripts/source_review.py status <source_id>
python3 scripts/source_review.py claim-status <claim_id>
python3 scripts/fact_db.py backup
python3 scripts/fact_db.py snapshot
python3 scripts/fact_db.py restore-test var/backups/<file>.sqlite
```

Use a temporary database for tests:

```bash
python3 scripts/fact_db.py --db /tmp/fact-test.sqlite init
python3 scripts/fact_db.py --db /tmp/fact-test.sqlite validate
```

## Migration rules

1. Never edit an applied migration.
2. Add a new numbered migration.
3. Run it on a clean database.
4. Run `validate`.
5. Generate a SQL snapshot.
6. Commit the migration and snapshot reference.

## Schema groups

- sources and provenance;
- chapters, sections, definitions, theorems, Lean declarations;
- mechanisms, objects, laws, composition edges;
- translations;
- numerical models, claims, runs, outputs, reproductions;
- routes, editorial pages, feedback targets;
- builds, artifacts, change log.

## Current status

Implemented:

- schema `0001_init`, `0002_content_links`, `0003_composite_local_ids`, `0004_display_order`, `0005_source_reviews`, `0006_source_review_report`;
- migration runner;
- integrity and foreign-key validation;
- status counts;
- legacy import from generated JSON/Markdown;
- deterministic fact-layer export;
- entity-level parity report;
- append-only source review events;
- binary backup;
- SQL snapshot;
- restore test.

Not yet implemented:

- byte-for-byte export parity with the current agent contract;
- route cleanup for out-of-scope English human pages;
- navigation edges.

These are tracked in `docs/DATABASE_ARCHITECTURE_v1.0_20261214.md`.

## Non-negotiable rules

- The database is not web-served.
- JSON/TXT are generated from the database after cutover.
- Chinese HTML is generated from the database plus translations.
- English human pages are out of current scope.
- Status axes remain separate.
- No source review status is set without a stored review event and report hash.
