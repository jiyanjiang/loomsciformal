# D1 daily digest page — checkpoint and acceptance criteria

Date: 2026-12-15
Status: D1 implemented; awaiting scope-owner acceptance; pause before D2.

## 1. Scope of this checkpoint

Included:

- C1 page `/formal/zh/digest/` showing the latest daily triage batch;
- home auxiliary navigation link `/formal/zh/digest/`;
- display of the latest 5 triage cards, top pick badge, lane, 32GB
  feasibility, gate suggestion, confidence/deep-read status, abstract excerpt;
- explicit "triage is not reproduction / no claim / no evidence_status change"
  notice;
- route registry entry and build/audit coverage.

Not included (D2/D3):

- user feedback file (`keep/defer/skip/promote_to_reproduction`);
- reproduction queue automation;
- scheduled launchd loading or automatic nightly execution;
- PDF fetch and LLM deep reading;
- fact-layer claims, source cards, or numeric evidence from triage items.

## 2. Acceptance / self-check criteria

- [x] `scripts/verify.sh` passes (32 Python tests; DB validation/parity; Lean
  104 declarations / 3 axioms; site build);
- [x] `/formal/zh/digest/` exists and renders the latest batch
  `triage-2026-12-15-01` with 5 cards;
- [x] `top_pick` `2501.14017` is visibly marked `TOP PICK`;
- [x] each card exposes arXiv link, title, metadata, lane, 32GB feasibility,
  gate suggestion, score, deep-read/PDF status, and a short abstract excerpt;
- [x] page explicitly says triage is not reproduction, does not create a
  claim, and does not change `evidence_status`;
- [x] home auxiliary navigation links to `/formal/zh/digest/`;
- [x] site audit: 68 HTML pages, 1001 internal references, 0 broken;
- [x] no `/formal/book/` or `/formal/preview/`;
- [x] no new claim/source/run/reproduction added by D1;
- [x] release/tag v0.46.0 published and live site checked;
- [x] TAA backup recorded for this checkpoint (`LoomSci_Formal_Backup_20261215T084408Z.zip`, SHA-256 `1694f8e19bd8f9035399929e971c4dd1810b1711720b601f3c9479849b024b33`).

## 3. Pause rule

After the above release criteria are met, **stop at D1 checkpoint**. Do not
start D2 feedback, D3 automatic scheduling, or LLM deep-reading/PDF enrichment
until a new explicit scope decision.
