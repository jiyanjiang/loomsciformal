-- Knowledge cards are standard, reusable knowledge units that can be added
-- when a reproduction exposes a missing prerequisite. They are separate from
-- paper-specific claims and form the chronological human-readable feed.

CREATE TABLE knowledge_cards (
    card_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('definition', 'model', 'method', 'theorem', 'convention')),
    domain TEXT NOT NULL,
    summary_markdown TEXT NOT NULL,
    notation_refs_json TEXT NOT NULL DEFAULT '[]',
    textbook_anchor TEXT,
    entered_at TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'draft', 'deprecated')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_knowledge_cards_entered ON knowledge_cards(entered_at DESC);
