-- Content types and link tables discovered while importing the legacy JSON.
-- Apply after 0001_init.

ALTER TABLE chapters ADD COLUMN mechanism_ref TEXT;
ALTER TABLE theorems ADD COLUMN lean_target TEXT;
ALTER TABLE mechanisms ADD COLUMN conditions_json TEXT NOT NULL DEFAULT '[]';
ALTER TABLE mechanisms ADD COLUMN hashes_json TEXT NOT NULL DEFAULT '{}';
ALTER TABLE mechanisms ADD COLUMN outputs_json TEXT NOT NULL DEFAULT '[]';
ALTER TABLE mechanisms ADD COLUMN statement_audit_ref TEXT;

CREATE TABLE exercises (
    exercise_id TEXT PRIMARY KEY,
    chapter_id TEXT NOT NULL REFERENCES chapters(chapter_id) ON DELETE CASCADE,
    difficulty TEXT NOT NULL DEFAULT 'basic',
    body_markdown TEXT NOT NULL,
    order_index INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE exercise_answers (
    exercise_id TEXT PRIMARY KEY REFERENCES exercises(exercise_id) ON DELETE CASCADE,
    body_markdown TEXT NOT NULL
);

CREATE TABLE run_claims (
    run_id TEXT NOT NULL REFERENCES numerical_runs(run_id) ON DELETE CASCADE,
    claim_id TEXT NOT NULL REFERENCES numerical_claims(claim_id) ON DELETE CASCADE,
    PRIMARY KEY (run_id, claim_id)
);

CREATE TABLE reproduction_runs (
    reproduction_id TEXT NOT NULL REFERENCES reproductions(reproduction_id) ON DELETE CASCADE,
    run_id TEXT NOT NULL REFERENCES numerical_runs(run_id) ON DELETE CASCADE,
    PRIMARY KEY (reproduction_id, run_id)
);

CREATE INDEX idx_exercises_chapter ON exercises(chapter_id, order_index);
CREATE INDEX idx_run_claims_claim ON run_claims(claim_id);
CREATE INDEX idx_reproduction_runs_run ON reproduction_runs(run_id);
