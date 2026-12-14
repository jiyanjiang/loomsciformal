-- Store the review report reference and hash on the source card for display.

ALTER TABLE sources ADD COLUMN review_report TEXT;
ALTER TABLE sources ADD COLUMN review_report_sha256 TEXT;
