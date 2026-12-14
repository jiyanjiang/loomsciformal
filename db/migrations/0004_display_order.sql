-- Preserve legacy display order for status tables and numerical output tables.

ALTER TABLE theorems ADD COLUMN display_order INTEGER NOT NULL DEFAULT 0;
ALTER TABLE run_outputs ADD COLUMN order_index INTEGER NOT NULL DEFAULT 0;
