# D2 feedback and single-slot reproduction queue — checkpoint

Date: 2026-12-15
Status: D2 implemented; awaiting acceptance; pause before D3.

## Scope

Record human feedback on triage cards and manage a single-slot reproduction
queue from a local file + CLI. No automatic reproduction, no claim creation,
no scheduling.

## Acceptance criteria

- [x] `library/triage/feedback.json` initialized with empty feedback/queue and
  append-only event fields;
- [x] `scripts/triage_feedback.py` supports `set`, `queue-complete`, `status`;
- [x] actions `keep / defer / skip / promote_to_reproduction` recorded;
- [x] queue WIP=1 enforced (second promotion rejected until active item is
  completed/cancelled);
- [x] digest page shows per-card `用户反馈` and `复现队列（WIP=1）`;
- [x] no fabricated user feedback in initial file (all cards show 未处理);
- [x] tests pass (feedback CLI + digest rendering) and `scripts/verify.sh`
  passes;
- [x] release v0.48.0 published and live page verified;
- [x] TAA backup recorded (`LoomSci_Formal_Backup_20261215T092648Z.zip`, SHA-256 `3710b59c71237e376982b467545173f7336a83302700cd5b8b14f0867ec99387`).

## Pause rule

Stop after D2 acceptance; D3 automatic scheduling/translation automation
requires a new explicit scope decision.
