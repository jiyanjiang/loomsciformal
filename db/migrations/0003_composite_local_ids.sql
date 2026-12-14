-- Section IDs and mechanism object IDs are locally scoped in the legacy JSON.
-- They repeat across chapters/mechanisms, so the database uses composite keys.
-- This migration runs before the first full import.

DROP TABLE IF EXISTS chapter_sections;
CREATE TABLE chapter_sections (
    section_id TEXT NOT NULL,
    chapter_id TEXT NOT NULL REFERENCES chapters(chapter_id) ON DELETE CASCADE,
    heading TEXT NOT NULL,
    body_markdown TEXT NOT NULL DEFAULT '',
    order_index INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (chapter_id, section_id)
);

DROP TABLE IF EXISTS mechanism_objects;
CREATE TABLE mechanism_objects (
    object_id TEXT NOT NULL,
    mechanism_id TEXT NOT NULL REFERENCES mechanisms(mechanism_id) ON DELETE CASCADE,
    domain TEXT NOT NULL DEFAULT '',
    fields_json TEXT NOT NULL DEFAULT '{}',
    order_index INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (mechanism_id, object_id)
);

CREATE INDEX idx_sections_chapter ON chapter_sections(chapter_id, order_index);
CREATE INDEX idx_objects_mechanism ON mechanism_objects(mechanism_id, order_index);
