# D2.1 privacy and homepage link checkpoint

Date: 2026-12-15
Status: implemented; awaiting acceptance; D3 paused.

## Scope

Remove personal hardware details from public C1 pages and make the daily
digest clearly reachable from the homepage; clarify latest-batch vs full
archive semantics.

## Acceptance criteria

- [x] public digest page uses `本地可行性` instead of `32GB 可行性`;
- [x] public C1 content has no `32GB`/`MBP` mentions;
- [x] homepage has a dedicated `每日文献初筛` section and button to
  `/formal/zh/digest/` (plus auxiliary/reading-guide links);
- [x] digest page states it shows only the latest triage batch, not all
  literature/knowledge cards; links to the knowledge-card archive;
- [x] digest test asserts no `32GB`;
- [x] verify passes and site audit has 0 broken links;
- [ ] release v0.49.0 published and live checked;
- [ ] TAA backup recorded.

## Pause rule

After D2.1 acceptance, pause before D3 (automatic scheduling/translation
automation) unless a new scope decision is made.
