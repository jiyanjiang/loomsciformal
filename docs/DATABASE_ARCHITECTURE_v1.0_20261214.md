# LoomSci Formal — database-first architecture v1.0

Date: 2026-12-14
Status: implementation plan plus executable foundation.
Scope: SQLite fact layer, agent exports, Chinese edition rendering. English
human edition is out of scope.

## 1. Decision

SQLite is the local operational fact store. It is not a public web page and it
is not shipped as the human reading layer.

```text
SQLite fact_layer.sqlite
  ├── export JSON/TXT for agents
  ├── render Chinese human edition
  └── future: render English edition only after authorization
```

JSON/TXT and HTML are derived outputs. They are not edited by hand.

## 2. Why SQLite

- single-file local database;
- no external service required for the current single-author workflow;
- transactional writes;
- foreign keys and check constraints;
- JSON1 support for flexible nested fields;
- easy backup and snapshot;
- Python standard-library driver;
- natural migration path to PostgreSQL if concurrency and multi-user editing
  become necessary.

PostgreSQL is a future option, not a current requirement. The schema should
avoid SQLite-only assumptions that prevent a later migration.

## 3. Directory layout

```text
db/
  migrations/
    0001_init.sql
  snapshots/
    .gitkeep
    fact_layer-<timestamp>.sql      # generated SQL text snapshots
  README.md

scripts/
  fact_db.py                       # init/migrate/validate/status/backup/snapshot
  build_public.py                  # renderer (to be cut over to DB)
  build.py                         # legacy JSON/Markdown builder
  check_lean.py
  verify.sh
  verify_numerics.sh

var/
  fact_layer.sqlite                # local working database, gitignored
  backups/
    fact_layer-<timestamp>.sqlite  # binary backups, gitignored
```

The binary database is not committed to git. Versioned SQL snapshots in
`db/snapshots/` are the recovery and review artifact. CI restores a snapshot to
SQLite before export and build.

## 4. Data flow

```text
legacy JSON/Markdown (one-time import seed)
        │
        ▼
db/migrations + fact_db.py import
        │
        ▼
SQLite fact_layer.sqlite
        │
        ├── fact_db.py export
        │     ├── /formal/data/facts/**
        │     ├── /formal/data/en/**
        │     └── /formal/llms.txt
        │
        └── build_public.py --db
              ├── /formal/ (project portal)
              ├── /formal/zh/**
              └── static artifacts (Lean, numerical)
```

Important: after cutover, the legacy JSON files are **outputs or import seeds**,
not the editable source.

## 5. Schema groups

### 5.1 Sources and provenance

- `sources`: source cards and reference records.
- `source_refs`: links from chapters, definitions, theorems, mechanisms,
  models, claims, and reproductions to sources.

Rules:

- stable `source_id`;
- `kind` distinguishes a full source card from a lightweight reference;
- `review_status` is separate from `technical_audit_json`;
- license and redistribution boundary are stored;
- no source review status is inferred from a citation.

### 5.2 Formal content

- `chapters`
- `chapter_sections`
- `definitions`
- `theorems`
- `lean_declarations`
- `mechanisms`
- `mechanism_objects`
- `mechanism_laws`
- `composition_edges`
- `translations`

Rules:

- theorem IDs and mechanism IDs are stable;
- `formal_status`, `statement_audit`, and source review are separate columns;
- Lean declarations are linked to their theorem or mechanism law;
- Chinese text is stored in `translations`, never by creating a second theorem;
- English technical canonical text is stored in the base columns.

### 5.3 Numerical evidence

- `numerical_models`
- `numerical_claims`
- `numerical_runs`
- `run_outputs`
- `reproductions`
- `reproduction_claims`
- `reproduction_values`

Rules:

- run manifests are stored as immutable JSON plus extracted query columns;
- output hashes are verified before export;
- `numerical_status` is derived from run records, not stored as a hand-written
  claim badge;
- reproduction status is separate from numerical status;
- source review is separate from reproduction status.

### 5.4 Presentation and routes

- `routes`: every generated HTML route, language, page type, enabled flag.
- `editorial_pages`: part pages, problem sets, labs, project portal, and other
  non-chapter prose.
- `feedback_targets`: issue/discussion anchors.

Rules:

- the renderer iterates over `routes`, not an ad-hoc Python list;
- a route not in the database is not generated;
- current routes are Chinese human pages + the English project portal;
- English human edition routes are not inserted until authorized.

This is not a complex “refusal system”. It is simply the page registry. The
database is the page plan.

### 5.5 Operations

- `builds`: build metadata and manifest.
- `artifacts`: Lean, numerical, site artifacts and hashes.
- `change_log`: append-only entity change history.

## 6. Status axes

The database stores axes separately:

```text
theorems.formal_status
theorems.statement_audit
mechanisms.source_review_status
mechanisms.numerical_status
mechanisms.composition_status
mechanisms.evidence_status
numerical_claims.source_review_status
numerical_claims.evidence_status
reproductions.status
```

The export/render layer computes `status_axes` objects. It must not write a
single merged status back into the database.

## 7. Migration and import

### Phase A — Foundation

Executable now:

```bash
python3 scripts/fact_db.py init
python3 scripts/fact_db.py validate
python3 scripts/fact_db.py status
python3 scripts/fact_db.py backup
python3 scripts/fact_db.py snapshot
python3 scripts/fact_db.py restore-test var/backups/<file>.sqlite
```

The migration runner:

- creates `schema_migrations`;
- applies `db/migrations/*.sql` in lexical order;
- records version and checksum;
- refuses to apply a mismatched migration set;
- runs with foreign keys enabled.

### Phase B — Import

Implement `fact_db.py import` from the current seed:

```text
content/en/condensed-matter/*.md
content/en/mechanisms/*.json
content/zh/condensed-matter/*.zh.json
content/zh/part-1/*.md
content/en/references.json
library/models/*.json
library/claims/*.json
library/runs/*.json
library/reproductions/*.json
library/sources/*.json
data/en/index.json
data/en/theorems.json
data/en/mechanisms.json
```

The importer must be idempotent:

- upsert by stable ID;
- never create a second ID for an existing fact;
- validate relations before commit;
- one transaction per import run;
- write `change_log` entries.

### Phase C — Export parity

Add:

```bash
python3 scripts/fact_db.py export --out data/
```

Exports:

```text
data/facts/**
data/en/**
llms.txt
build-manifest.json
```

Parity gate:

- canonical JSON is compared with the current generated snapshots;
- differences are allowed only for build metadata, timestamps, and explicitly
  documented schema additions;
- no content difference is waived without review.

### Phase D — Render cutover

Change `build_public.py` to read the database:

```bash
python3 scripts/build_public.py --db var/fact_layer.sqlite --out dist/formal
```

The renderer:

- reads `routes`;
- reads chapter/theorem/mechanism/numerical/editorial data;
- reads Chinese translations;
- writes only registered routes;
- writes a build manifest with DB snapshot hash and schema version.

HTML parity gate:

- Chinese page IDs, titles, theorem statements, and statuses must match the
  previous build;
- only version/cache metadata may differ;
- link and responsive audits must pass.

### Phase E — Cutover

- the SQL snapshot becomes the versioned recovery artifact;
- JSON/TXT are generated from the database;
- the legacy builders are marked import-only;
- the database is backed up before and after cutover;
- a restore drill is performed on a clean machine.

## 8. Editing workflow

Normal edits do not use ad-hoc JSON edits.

```text
edit command / migration
  -> transaction
  -> validate
  -> change_log
  -> export
  -> build
  -> audit
  -> release
```

For the current single-author phase, `fact_db.py edit` can be a thin CLI over
SQL. Later, a small editorial UI can write to the same database.

The exported JSON/TXT must be treated as read-only artifacts. If an export is
wrong, fix the database or exporter, not the export file.

## 9. Build pipeline

```bash
# 1. Restore or create the local database
python3 scripts/fact_db.py init
# or: cp snapshot -> sqlite / apply migrations

# 2. Validate
python3 scripts/fact_db.py validate

# 3. Export agent data
python3 scripts/fact_db.py export --out data/

# 4. Build Chinese site
python3 scripts/build_public.py --db var/fact_layer.sqlite --out dist/formal

# 5. Verify
scripts/verify.sh

# 6. Snapshot and back up
python3 scripts/fact_db.py snapshot
python3 scripts/fact_db.py backup

# 7. Publish
# deploy dist/formal to loomsci_com/formal
```

## 10. Production controls

### Determinism

- stable SQL ordering in every export;
- canonical JSON formatting;
- no random IDs;
- no current timestamp in content fields;
- build metadata separated from content.

### Transactions

- one writer at a time;
- `BEGIN IMMEDIATE` for writes;
- foreign keys enabled;
- failure rolls back;
- `change_log` appended in the same transaction.

### Integrity

`fact_db.py validate` checks:

- SQLite integrity;
- foreign-key violations;
- schema/migration mismatch;
- empty IDs;
- invalid route language;
- malformed routes.

The export stage additionally checks:

- theorem-to-Lean mapping counts;
- run output hashes;
- source references resolve;
- feedback targets resolve;
- Chinese translations point to existing IDs.

### Backup and restore

- binary backup before every release;
- SQL snapshot at every release;
- retain at least the last 14 daily and last 10 release snapshots;
- restore test on a clean machine;
- snapshot checksum recorded in the release manifest.

### Security

- database file is local and not web-served;
- file permissions restricted to the build user;
- no secrets or credentials in the database;
- source cards record license boundaries;
- no public write access to the database.

### Deployment

- site build consumes an immutable DB snapshot;
- static output is atomic;
- previous release remains available for rollback;
- cache bust uses the release version.

## 11. Rollback

If a release fails:

1. stop publication;
2. restore the previous SQL snapshot to a clean database;
3. rebuild from that snapshot;
4. compare build manifest and hashes;
5. redeploy the previous site artifact;
6. record an incident note.

Do not repair a failed release by hand-editing exported JSON or HTML.

## 12. Open decisions

- Whether `content/en` and `content/zh` remain import-only after cutover or
  become generated Markdown review artifacts.
- Whether SQL snapshots live in git or object storage.
- Whether a future PostgreSQL service is needed for multi-author editing.
- When the English human edition is authorized and what its route is.
- How much of the source-review workflow becomes a database state machine.

## 13. Current implementation status

Implemented:

- `db/migrations/0001_init.sql`, `0002_content_links.sql`,
  `0003_composite_local_ids.sql`, `0004_display_order.sql`;
- `scripts/fact_db.py` with init, migrate, import, validate, status, export,
  parity, backup, snapshot, restore-test;
- `scripts/fact_layer_io.py` legacy import, deterministic fact export, and
  entity-level parity report;
- `scripts/backup_to_taa.py` and TAA backup SOP;
- `scripts/verify.sh` now runs migration, import, export, and parity in a
  temporary database;
- design freeze and SOPs.

Current parity result:

```text
chapter_count, theorem_count, mechanism_count, source_count,
model_count, claim_count, run_count, reproduction_count,
exercise_count, chapter_ids, theorem_ids, mechanism_ids,
source_ids, run_ids, theorem_statuses, run_output_hashes,
claim_source_evidence, reproduction_statuses
```

All checks pass.

Not yet implemented:

- byte-for-byte parity with the existing `data/en` and `data/facts` agent
  contract;
- navigation edge generation;
- route cleanup and English page removal.

Phase D renderer cutover is implemented: the Chinese pages are built from SQLite
and match the legacy Chinese HTML byte-for-byte (after the page scope cleanup).
The remaining work is byte-level agent-export parity and navigation edge
generation.
