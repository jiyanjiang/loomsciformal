# LoomSci Formal — release and operations SOP v1.0

Date: 2026-12-14
Scope: database backup, build, verification, deployment, rollback, incident
response.

## 1. Release principles

- Deploy derived artifacts, not the local database.
- A release must be reproducible from a SQL snapshot or a clean database.
- The previous release must remain available for rollback.
- No release may contain unauthorized English human pages.
- No release may promote evidence status by prose.
- No database write may bypass validation and change logging.

## 2. Pre-release checklist

- [ ] Current scope is respected: fact layer + Chinese edition only.
- [ ] No unauthorized English human page is present.
- [ ] Design freeze is unchanged, or a v1.1 decision exists.
- [ ] Database migrations are committed.
- [ ] Database validates.
- [ ] Export parity passes.
- [ ] Chinese pages build.
- [ ] `scripts/verify.sh` passes.
- [ ] Numerical tests pass.
- [ ] Source review status is honest.
- [ ] Backup and snapshot created.

## 3. Database operations

### 3.1 Initialize

```bash
python3 scripts/fact_db.py init
```

### 3.2 Migrate

```bash
python3 scripts/fact_db.py migrate
python3 scripts/fact_db.py validate
python3 scripts/fact_db.py status
```

### 3.3 Snapshot and backup

```bash
python3 scripts/fact_db.py snapshot
python3 scripts/fact_db.py backup
```

Snapshot:

```text
db/snapshots/fact_layer-<timestamp>.sql
```

Binary backup:

```text
var/backups/fact_layer-<timestamp>.sqlite
```

Record both hashes in the release manifest.

### 3.4 Restore test

```bash
python3 scripts/fact_db.py restore-test var/backups/<file>.sqlite
```

Run a restore test on a clean machine before relying on a backup.

## 4. Build

```bash
python3 scripts/fact_db.py validate
python3 scripts/fact_db.py export --out data/
python3 scripts/build_public.py --db var/fact_layer.sqlite --out dist/formal
scripts/verify.sh
```

The build must record:

- git commit;
- schema version;
- DB snapshot hash;
- Python/dependency versions;
- export hashes;
- page count;
- artifact hashes.

## 5. Verification gates

### G1 — Data integrity

- `PRAGMA integrity_check` is `ok`.
- `PRAGMA foreign_key_check` is empty.
- migrations match schema.
- no empty IDs.
- routes are well formed.

### G2 — Fact integrity

- theorem → Lean mapping is complete for proved theorems.
- only allowed axioms.
- no `sorry`, `admit`, `native_decide`.
- source refs resolve.
- feedback targets resolve.
- numerical run output hashes match.

### G3 — Export parity

- canonical JSON matches the previous snapshot except allowed metadata.
- agent contract paths exist.
- `llms.txt` is English-only and current.

### G4 — Human pages

- Chinese pages build.
- no raw `$`.
- no MathJax errors.
- 390/768/1200 no horizontal overflow.
- internal links resolve.
- figures name literature and computed values.

### G5 — Scope

- no English human page is published except the English project portal.
- no `/formal/book/`, `/formal/preview/`, or English chapter HTML.
- `/formal/` is the project portal, not a mixed language page.

## 6. Deploy

1. Build immutable output.
2. Upload to a versioned directory.
3. Switch the live path atomically.
4. Verify:
   - `/formal/` 200 and correct language;
   - `/formal/zh/` 200;
   - `/formal/llms.txt` 200;
   - `/formal/data/facts/index.json` 200;
   - a sample chapter page;
   - a numerical claim page;
   - 390/768/1200 spot check.
5. Record deployment ID and artifact hashes.

## 7. Rollback

If a release fails:

1. stop publication;
2. restore the previous SQL snapshot;
3. rebuild;
4. compare build manifest and hashes;
5. redeploy the previous site artifact;
6. record an incident note.

Do not hand-edit deployed HTML or JSON.

## 8. Incident response

Trigger examples:

- unauthorized language edition;
- broken route;
- status inflation;
- database corruption;
- run hash mismatch;
- source review error;
- security issue.

Procedure:

1. Freeze the affected scope.
2. Record an incident ID.
3. Identify affected facts, pages, and artifacts.
4. Contain without deleting evidence.
5. Restore last known good state.
6. Add a regression test or guard.
7. Write a post-incident note.
8. Update the SOP.

The 2026-12-14 English E1 incident is the reference example:
`INCIDENT_2026-12-14_E1_ENGLISH.md`.

## 9. Backup retention

- keep last 14 daily binary backups;
- keep last 10 release SQL snapshots;
- keep at least 2 off-machine copies;
- test restore quarterly;
- record restore-test result.

## 10. Security

- database files are not served by the web server;
- local DB permissions are restricted;
- no credentials in the database;
- source licenses are recorded;
- release artifacts are immutable;
- write access is limited to the build/editor environment.

## 11. Change control

- Routine Chinese content: normal release flow.
- English human content: frozen unless explicitly authorized.
- URL/edition changes: v1.1 decision.
- Schema changes: migration + validation + parity.
- Emergency cleanup: separate incident branch and post-incident note.

## 12. Operational metrics

- build duration;
- export parity failures;
- DB integrity failures;
- restore-test success;
- broken links;
- MathJax errors;
- page overflow;
- source-review coverage;
- unauthorized route attempts;
- issue response time.
