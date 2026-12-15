# D1.1 Chinese translation overlay — checkpoint

Date: 2026-12-15
Status: implemented; awaiting acceptance; pause before D2.

## Scope

Translate the C1 digest card fields for the current triage batch:
`title_zh`, `one_sentence_problem_zh`, `main_claim_zh`. Keep original English
title as searchable secondary line. No batch/card fact changes; no claims.

## Acceptance criteria

- [x] five overlays exist under `content/zh/triage/` for batch
  `triage-2026-12-15-01`;
- [x] `/formal/zh/digest/` shows Chinese titles, one-sentence problems and
  abstract clues, with original English titles retained;
- [x] translation status is visible (`agent-draft`, AI draft, arXiv original
  governs);
- [x] missing overlay path falls back with `中文译文待补`;
- [x] `scripts/verify.sh` passes (32 tests) and site audit has 0 broken links;
- [x] no claim/source/run/reproduction added.

## Pause rule

Stop after this translation checkpoint; D2 feedback and D3 automatic
translation/scheduling require a new explicit scope decision.
