-- LoomSci Formal fact layer schema v1
-- SQLite 3.37+ recommended. Apply with scripts/fact_db.py migrate.
-- The migration runner creates and manages schema_migrations separately.

PRAGMA foreign_keys = ON;

CREATE TABLE sources (
    source_id TEXT PRIMARY KEY,
    kind TEXT NOT NULL CHECK (kind IN ('reference', 'source_card')),
    title TEXT NOT NULL,
    authors_json TEXT NOT NULL DEFAULT '[]',
    year INTEGER,
    source_type TEXT NOT NULL DEFAULT 'other'
        CHECK (source_type IN ('paper', 'book', 'review', 'dataset', 'software', 'other')),
    url TEXT,
    identifiers_json TEXT NOT NULL DEFAULT '{}',
    license TEXT,
    abstract TEXT,
    review_status TEXT NOT NULL DEFAULT 'pending'
        CHECK (review_status IN ('pending', 'reviewed', 'flagged')),
    technical_audit_json TEXT,
    notes TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chapters (
    chapter_id TEXT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    subtitle TEXT NOT NULL DEFAULT '',
    part INTEGER NOT NULL DEFAULT 1,
    part_title TEXT NOT NULL DEFAULT '',
    order_index INTEGER NOT NULL DEFAULT 0,
    reading_minutes INTEGER,
    translation_status TEXT NOT NULL DEFAULT 'source',
    prerequisites_json TEXT NOT NULL DEFAULT '[]',
    node_refs_json TEXT NOT NULL DEFAULT '[]',
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chapter_sections (
    section_id TEXT PRIMARY KEY,
    chapter_id TEXT NOT NULL REFERENCES chapters(chapter_id) ON DELETE CASCADE,
    heading TEXT NOT NULL,
    body_markdown TEXT NOT NULL DEFAULT '',
    order_index INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE definitions (
    definition_id TEXT PRIMARY KEY,
    chapter_id TEXT NOT NULL REFERENCES chapters(chapter_id) ON DELETE CASCADE,
    body_markdown TEXT NOT NULL,
    lean_target TEXT,
    order_index INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE theorems (
    theorem_id TEXT PRIMARY KEY,
    chapter_id TEXT NOT NULL REFERENCES chapters(chapter_id) ON DELETE CASCADE,
    statement_markdown TEXT NOT NULL,
    formal_status TEXT NOT NULL DEFAULT 'unstated'
        CHECK (formal_status IN ('unstated', 'statement_review', 'proof_open', 'proved')),
    statement_audit TEXT NOT NULL DEFAULT 'pending'
        CHECK (statement_audit IN ('pending', 'passed', 'flagged')),
    lean_file TEXT,
    assumptions_json TEXT NOT NULL DEFAULT '[]',
    dependencies_json TEXT NOT NULL DEFAULT '[]',
    order_index INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE lean_declarations (
    owner_type TEXT NOT NULL CHECK (owner_type IN ('theorem', 'mechanism_law')),
    owner_id TEXT NOT NULL,
    declaration TEXT NOT NULL,
    lean_file TEXT NOT NULL,
    order_index INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (owner_type, owner_id, declaration)
);

CREATE TABLE mechanisms (
    mechanism_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    representation TEXT,
    params_json TEXT NOT NULL DEFAULT '{}',
    source_review_status TEXT NOT NULL DEFAULT 'pending'
        CHECK (source_review_status IN ('pending', 'reviewed', 'flagged')),
    numerical_status TEXT NOT NULL DEFAULT 'not_run'
        CHECK (numerical_status IN ('not_run', 'passed', 'failed', 'not_applicable')),
    composition_status TEXT NOT NULL DEFAULT 'none'
        CHECK (composition_status IN ('none', 'candidate', 'typed', 'verified')),
    evidence_status TEXT NOT NULL DEFAULT 'open'
        CHECK (evidence_status IN ('open', 'partial', 'supported', 'confirmed'))
);

CREATE TABLE mechanism_objects (
    object_id TEXT PRIMARY KEY,
    mechanism_id TEXT NOT NULL REFERENCES mechanisms(mechanism_id) ON DELETE CASCADE,
    domain TEXT NOT NULL DEFAULT '',
    fields_json TEXT NOT NULL DEFAULT '{}',
    order_index INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE mechanism_laws (
    law_id TEXT PRIMARY KEY,
    mechanism_id TEXT NOT NULL REFERENCES mechanisms(mechanism_id) ON DELETE CASCADE,
    statement_markdown TEXT NOT NULL,
    formal_status TEXT NOT NULL DEFAULT 'unstated'
        CHECK (formal_status IN ('unstated', 'statement_review', 'proof_open', 'proved')),
    statement_audit TEXT NOT NULL DEFAULT 'pending'
        CHECK (statement_audit IN ('pending', 'passed', 'flagged')),
    lean_file TEXT,
    assumptions_json TEXT NOT NULL DEFAULT '[]',
    order_index INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE composition_edges (
    from_mechanism_id TEXT NOT NULL REFERENCES mechanisms(mechanism_id) ON DELETE CASCADE,
    to_mechanism_id TEXT NOT NULL REFERENCES mechanisms(mechanism_id) ON DELETE CASCADE,
    status TEXT NOT NULL DEFAULT 'none'
        CHECK (status IN ('none', 'candidate', 'typed', 'verified')),
    note TEXT NOT NULL DEFAULT '',
    PRIMARY KEY (from_mechanism_id, to_mechanism_id)
);

CREATE TABLE source_refs (
    owner_type TEXT NOT NULL CHECK (
        owner_type IN (
            'chapter', 'definition', 'theorem', 'mechanism', 'mechanism_law',
            'numerical_model', 'numerical_claim', 'reproduction'
        )
    ),
    owner_id TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES sources(source_id) ON DELETE CASCADE,
    role TEXT NOT NULL DEFAULT 'reference'
        CHECK (role IN ('reference', 'target', 'method', 'data', 'license')),
    order_index INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (owner_type, owner_id, source_id, role)
);

CREATE TABLE translations (
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    field TEXT NOT NULL,
    lang TEXT NOT NULL CHECK (lang IN ('zh-CN', 'en')),
    text TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (entity_type, entity_id, field, lang)
);

CREATE TABLE numerical_models (
    model_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    system_type TEXT NOT NULL
        CHECK (system_type IN ('quantum_lattice', 'classical_spin', 'continuum', 'other')),
    degrees_of_freedom TEXT NOT NULL,
    boundary_conditions TEXT NOT NULL,
    regime TEXT NOT NULL,
    parameters_json TEXT NOT NULL DEFAULT '[]',
    approximations_json TEXT NOT NULL DEFAULT '[]',
    formal_refs_json TEXT NOT NULL DEFAULT '[]',
    notes TEXT,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE numerical_claims (
    claim_id TEXT PRIMARY KEY,
    model_id TEXT NOT NULL REFERENCES numerical_models(model_id) ON DELETE CASCADE,
    title TEXT NOT NULL,
    page_slug TEXT NOT NULL UNIQUE,
    statement TEXT NOT NULL,
    observable TEXT NOT NULL,
    regime TEXT NOT NULL,
    formal_refs_json TEXT NOT NULL DEFAULT '{}',
    limitations_json TEXT NOT NULL DEFAULT '[]',
    result_columns_json TEXT NOT NULL DEFAULT '[]',
    source_review_status TEXT NOT NULL DEFAULT 'pending'
        CHECK (source_review_status IN ('pending', 'reviewed', 'flagged')),
    evidence_status TEXT NOT NULL DEFAULT 'open'
        CHECK (evidence_status IN ('open', 'partial', 'supported', 'confirmed')),
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE numerical_runs (
    run_id TEXT PRIMARY KEY,
    model_id TEXT NOT NULL REFERENCES numerical_models(model_id) ON DELETE CASCADE,
    status TEXT NOT NULL CHECK (status IN ('passed', 'failed')),
    method_json TEXT NOT NULL DEFAULT '{}',
    code_json TEXT NOT NULL DEFAULT '{}',
    environment_json TEXT NOT NULL DEFAULT '{}',
    parameters_json TEXT NOT NULL DEFAULT '{}',
    units_json TEXT NOT NULL DEFAULT '{}',
    seeds_json TEXT NOT NULL DEFAULT '[]',
    convergence_json TEXT NOT NULL DEFAULT '{}',
    validation_json TEXT NOT NULL DEFAULT '[]',
    results_json TEXT NOT NULL DEFAULT '[]',
    manifest_json TEXT NOT NULL,
    manifest_sha256 TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE run_outputs (
    run_id TEXT NOT NULL REFERENCES numerical_runs(run_id) ON DELETE CASCADE,
    path TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    size_bytes INTEGER,
    role TEXT NOT NULL DEFAULT 'output',
    PRIMARY KEY (run_id, path)
);

CREATE TABLE reproductions (
    reproduction_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    target TEXT NOT NULL,
    target_table TEXT,
    comparison_kind TEXT NOT NULL
        CHECK (comparison_kind IN ('analytic', 'formal', 'independent_method', 'paper_figure', 'paper_table', 'other')),
    comparison_metric TEXT NOT NULL,
    tolerance REAL NOT NULL,
    comparison_notes TEXT,
    status TEXT NOT NULL DEFAULT 'not_attempted'
        CHECK (status IN ('not_attempted', 'partial', 'qualitative', 'quantitative', 'cross_checked', 'source_confirmed')),
    limitations_json TEXT NOT NULL DEFAULT '[]',
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE reproduction_claims (
    reproduction_id TEXT NOT NULL REFERENCES reproductions(reproduction_id) ON DELETE CASCADE,
    claim_id TEXT NOT NULL REFERENCES numerical_claims(claim_id) ON DELETE CASCADE,
    PRIMARY KEY (reproduction_id, claim_id)
);

CREATE TABLE reproduction_values (
    reproduction_id TEXT NOT NULL REFERENCES reproductions(reproduction_id) ON DELETE CASCADE,
    label TEXT NOT NULL,
    value_json TEXT NOT NULL,
    order_index INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (reproduction_id, label)
);

CREATE TABLE routes (
    route TEXT PRIMARY KEY,
    lang TEXT NOT NULL CHECK (lang IN ('en', 'zh-CN')),
    page_type TEXT NOT NULL CHECK (
        page_type IN (
            'project_root', 'chapter', 'mechanism', 'status', 'reference',
            'numerics_index', 'numerical_claim', 'part', 'problem_set', 'lab',
            'preview', 'other'
        )
    ),
    owner_type TEXT,
    owner_id TEXT,
    enabled INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
    indexable INTEGER NOT NULL DEFAULT 0 CHECK (indexable IN (0, 1)),
    sort_order INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE editorial_pages (
    page_id TEXT PRIMARY KEY,
    route TEXT NOT NULL UNIQUE REFERENCES routes(route) ON DELETE CASCADE,
    title TEXT NOT NULL,
    lead TEXT NOT NULL DEFAULT '',
    body_markdown TEXT NOT NULL DEFAULT '',
    page_type TEXT NOT NULL DEFAULT 'other',
    meta_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE feedback_targets (
    feedback_id TEXT PRIMARY KEY,
    owner_type TEXT NOT NULL,
    owner_id TEXT NOT NULL,
    page_route TEXT,
    issue_url TEXT NOT NULL,
    discussion_url TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE builds (
    build_id TEXT PRIMARY KEY,
    version TEXT NOT NULL,
    schema_version TEXT NOT NULL,
    git_commit TEXT NOT NULL,
    db_snapshot_sha256 TEXT,
    status TEXT NOT NULL CHECK (status IN ('building', 'passed', 'failed', 'published')),
    manifest_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE artifacts (
    artifact_id INTEGER PRIMARY KEY AUTOINCREMENT,
    build_id TEXT NOT NULL REFERENCES builds(build_id) ON DELETE CASCADE,
    role TEXT NOT NULL,
    name TEXT NOT NULL,
    path TEXT,
    url TEXT,
    sha256 TEXT NOT NULL,
    size_bytes INTEGER,
    UNIQUE (build_id, name)
);

CREATE TABLE change_log (
    change_id INTEGER PRIMARY KEY AUTOINCREMENT,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    action TEXT NOT NULL CHECK (action IN ('insert', 'update', 'delete', 'publish', 'review')),
    actor TEXT NOT NULL DEFAULT 'system',
    changed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    diff_json TEXT NOT NULL DEFAULT '{}'
);

CREATE INDEX idx_chapters_order ON chapters(part, order_index);
CREATE INDEX idx_sections_chapter ON chapter_sections(chapter_id, order_index);
CREATE INDEX idx_definitions_chapter ON definitions(chapter_id, order_index);
CREATE INDEX idx_theorems_chapter ON theorems(chapter_id, order_index);
CREATE INDEX idx_lean_owner ON lean_declarations(owner_type, owner_id, order_index);
CREATE INDEX idx_laws_mechanism ON mechanism_laws(mechanism_id, order_index);
CREATE INDEX idx_objects_mechanism ON mechanism_objects(mechanism_id, order_index);
CREATE INDEX idx_source_refs_owner ON source_refs(owner_type, owner_id, order_index);
CREATE INDEX idx_source_refs_source ON source_refs(source_id);
CREATE INDEX idx_translations_lookup ON translations(entity_type, entity_id, lang);
CREATE INDEX idx_claims_model ON numerical_claims(model_id);
CREATE INDEX idx_runs_model ON numerical_runs(model_id, created_at);
CREATE INDEX idx_run_outputs_run ON run_outputs(run_id);
CREATE INDEX idx_repro_claims_claim ON reproduction_claims(claim_id);
CREATE INDEX idx_routes_lang_enabled ON routes(lang, enabled, page_type);
CREATE INDEX idx_editorial_pages_route ON editorial_pages(route);
CREATE INDEX idx_feedback_owner ON feedback_targets(owner_type, owner_id);
CREATE INDEX idx_artifacts_build ON artifacts(build_id);
CREATE INDEX idx_change_log_entity ON change_log(entity_type, entity_id, changed_at);
