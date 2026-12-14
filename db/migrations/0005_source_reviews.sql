-- Agent-first source review records. Reviews are append-only.
-- A source can be reviewed by an agent or a human, but reviewer_type is always
-- explicit in data and UI.

ALTER TABLE sources ADD COLUMN reviewer_type TEXT
    CHECK (reviewer_type IN ('agent', 'human'));
ALTER TABLE sources ADD COLUMN reviewer_id TEXT;
ALTER TABLE sources ADD COLUMN reviewer_runtime TEXT;
ALTER TABLE sources ADD COLUMN reviewed_at TEXT;
ALTER TABLE sources ADD COLUMN review_scope TEXT
    CHECK (review_scope IN ('target', 'method', 'background'));

ALTER TABLE source_refs ADD COLUMN review_scope TEXT NOT NULL DEFAULT 'background'
    CHECK (review_scope IN ('target', 'method', 'background'));

CREATE TABLE source_reviews (
    review_id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL REFERENCES sources(source_id) ON DELETE CASCADE,
    reviewer_type TEXT NOT NULL CHECK (reviewer_type IN ('agent', 'human')),
    reviewer_id TEXT NOT NULL,
    reviewer_runtime TEXT,
    review_scope TEXT NOT NULL CHECK (review_scope IN ('target', 'method', 'background')),
    decision TEXT NOT NULL CHECK (decision IN ('passed', 'flagged', 'pending')),
    target TEXT NOT NULL DEFAULT '',
    checklist_json TEXT NOT NULL DEFAULT '{}',
    notes TEXT NOT NULL DEFAULT '',
    evidence_ref TEXT,
    report_path TEXT,
    report_sha256 TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_source_reviews_source ON source_reviews(source_id, created_at);
CREATE INDEX idx_source_reviews_decision ON source_reviews(decision);
