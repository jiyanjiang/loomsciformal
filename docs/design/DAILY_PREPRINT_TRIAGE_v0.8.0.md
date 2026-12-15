# Daily preprint triage and reproduction portfolio — design v0.8.0

Date: 2026-12-15
Status: active (D0, D1, D1.1, D2, D2.1, D3 implemented)
Owner: project scope owner + agent/operator
Supersedes: `DAILY_PREPRINT_TRIAGE_v0.1.0.md`; D0 v0.3.0; D1 v0.4.0; D1.1 v0.5.0; D2 v0.6.0; D2.1 v0.7.0; D3 scheduler activation v0.8.0.

## 1. Goal

Use local arXiv metadata to read/triage 3-5 new preprints per day as a
personal reading assistant, then promote at most one promising item at a time
into a bounded verification/reproduction task.

```text
daily 3-5 triage cards
  -> daily digest
  -> 0-1 top pick promoted to reproduction queue
  -> readiness gate + 32GB compute sub-gate
  -> missing knowledge cards
  -> 1 bounded reproduction active at a time
  -> library update / research log
  -> feedback to next daily triage
```

Daily triage is breadth; reproduction is selective depth. Never auto-run
3-5 full reproductions per day.

## 2. Priority portfolio (current focus)

Ordered by user priority and local feasibility on MBP 32GB:

1. **Analytic formula / exact verification (highest priority)**
   - closed-form identities, exact counts, scaling laws, transfer matrices,
     exact symmetry relations;
   - cheap to run, deterministic, easy to audit, good source for knowledge
     cards;
   - examples already in library: inhomogeneous SSH scaling, dice-lattice
     Chern tuple (semi-analytic), spin-1 Kitaev Jacobsthal count;
   - preferable when a paper offers a clean equation/count target.

2. **Small-scale DMRG / TeNPy**
   - bounded 1D chains, finite sizes, modest bond dimensions;
   - explicit convergence and runtime checkpoint;
   - defer targets requiring large χ, 2D DMRG/VMC/PSG/pf-FRG, or GPU-scale
     tensor networks.

3. **Lean formalization / symbolic verification**
   - finite statements with explicit matrices/definitions;
   - statement audit + Lean kernel check when cost is small;
   - symbolic work can use Lean; SymPy is not currently installed in
     `numerics/.venv`, so adding it requires a small bounded dependency
     decision if needed;
   - Lean is a separate formal layer and does not replace source/numerical
     evidence.

4. **Triage-only / deferred**
   - papers without a bounded local target, or requiring unavailable compute,
     stay in the research log or `defer_for_base`; no public claim.

## 3. Daily triage batch

3-5 new papers per day from local parquet corpus:

```text
select:
  record_kind='new'
  target cond-mat categories
  exclude already-seen arXiv IDs
score:
  topic fit + analytic/Lean/small-DMRG feasibility + target clarity
  - heavy-compute penalty
output per item:
  triage card + recommended lane + promote flag
```

Each triage card records:

```text
arxiv_id / version / title / authors / date / categories
one_sentence_problem
main_claim
method_or_model
key_target
recommended_lane: analytic | small_dmrg | lean | defer
compute_feasibility_32gb
missing_standard_cards
gate_recommendation
confidence
```

Daily digest: 3-5 cards in one page, sorted by relevance/feasibility, with a
single "top pick" slot (optional, not mandatory).

## 4. Promotion and reproduction cadence

- **Daily:** 3-5 triage cards; 0-1 candidate promoted from digest to the
  reproduction queue.
- **Queue WIP:** at most **1 active bounded reproduction** at a time, to keep
  checkpoints and review quality.
- **After the active task:** it either completes a bounded target, stops at a
  partial/not_resolved checkpoint, or is deferred; then the next candidate may
  start.
- **Expected cadence:** analytic/exact verification can move in 1-2 days;
  small DMRG or Lean tasks may take longer; roughly 2-4 bounded reproductions
  per month is a realistic starting target, not a quota.
- A top pick is not automatically a full-paper reproduction: lock one bounded
  target (equation/count/figure/small finite statement) only.

### Gate sequence

```text
triage top pick
 -> readiness/novelty gate
 -> 32GB sub-target feasibility check
 -> K cards for missing standard knowledge
 -> re-gate
 -> bounded reproduction in the single active slot
 -> source review + research log + library/C1 update
```

If the gate returns `defer_for_base` or `exercise_only`, no reproduction slot
is consumed; record the decision and move on.

## 5. Interaction and summary layers

Five distinct human surfaces:

```text
1. Today's digest (3-5 triage cards, per day; low-visibility research log)
2. Triage/gate queue (keep / defer / promote / skip)
3. Knowledge cards archive (/formal/zh/knowledge-cards/, 30/page)
4. Numerical evidence pages (claims, manifests, reproductions)
5. Textbook chapters (systematic reading spine)
```

Human feedback on each item:

```text
keep
defer
skip
promote_to_reproduction
```

Feedback is recorded and can tune future triage query weights. LLM review is
continuous and recorded; human high-frequency use provides expert steering.

## 6. Checkpoints

- Daily batch stops at 3-5 items and one digest; no heavy run is launched by
  triage itself.
- Reproduction slot has explicit target, tolerance, compute/iteration/memory
  checkpoint, and stop rule.
- A failed/partial target is recorded honestly and stops; do not silently
  continue into a new architecture.
- Each batch/reproduction records its design/SOP versions and reviewer
  runtime.

## 7. Implementation phases

- **D0 (next):** triage batch schema + local parquet selector + 3-5 cards +
  daily markdown digest + top-pick field; no public page yet.
- **D1:** `/formal/zh/digest/` daily digest page linked from home; route and
  test.
- **D2:** user feedback file (`keep/defer/skip/promote`) and query-weight
  tuning.
- **D3:** optional scheduler/manual trigger; never auto-launch heavy
  reproduction without the single-slot gate.


## 8. D0 implementation status (2026-12-15)

Implemented:

- `scripts/daily_triage.py` — local parquet selection, dedupe, scoring,
  metadata/abstract triage cards, batch JSON, individual cards, daily Markdown
  digest, top-pick field;
- `scripts/run_daily_triage.sh` — wrapper using the local DuckDB-capable Python
  environment and logging under `var/logs/`;
- `ops/launchd/com.loomsci.daily-triage.plist` — macOS launchd template for
  daily 00:30 local run (not auto-loaded until explicitly installed);
- first batch `library/triage/batches/triage-2026-12-15-01.json`, cards in
  `library/triage/cards/`, digest `docs/research/triage/2026-12-15.md`.

D0 is metadata/abstract-only: PDF fetch and LLM deep reading are separate
follow-up steps. D1 (C1 daily digest page) and D2 (human feedback file) remain
pending.


## 9. D1 implementation status (2026-12-15)

Implemented:

- `/formal/zh/digest/` C1 daily digest page renders the latest triage batch
  with 5 cards, top-pick badge, lane/feasibility/gate fields, arXiv links, and
  abstract excerpts;
- home auxiliary navigation links to `/formal/zh/digest/`;
- page carries an explicit warning that triage is not reproduction, does not
  create claims, and does not change evidence status;
- route `/formal/zh/digest/` added to the route registry;
- no fact-layer claim/source/run/reproduction was added.

D1 stops at the checkpoint recorded in
`docs/research/D1_DAILY_DIGEST_CHECKPOINT_2026-12-15.md`. D2 feedback and D3
automatic scheduling are not started.


## 10. D1.1 Chinese translation overlay (2026-12-15)

The C1 digest is Chinese-readable:

- per-card Chinese overlays live at `content/zh/triage/<arxiv_id>.zh.json`;
- fields include `title_zh`, `one_sentence_problem_zh`, `main_claim_zh`,
  translation status/translator metadata;
- the digest page renders Chinese title, one-sentence problem and abstract
  clue when an overlay exists, keeps the original English title for search,
  and displays `中文译文待补` if an overlay is missing;
- translation is an LLM agent draft (`agent-draft`), recorded on the page;
- English batch/cards remain the canonical triage record; translation overlay
  does not create claims or change evidence status.

Daily flow addition: after D0 selection/batch creation, produce/refresh the
Chinese overlay for the 3-5 cards before or alongside public digest display
(D2/D3 can automate translation later).


## 11. D2 feedback and single-slot reproduction queue (2026-12-15)

Implemented:

- `library/triage/feedback.json` with schema `loomsci.triage.feedback.v1`
  storing current feedback, reproduction queue and append-only events;
- `scripts/triage_feedback.py`:
  - `set <arxiv_id> keep|defer|skip|promote_to_reproduction [--note ...]`;
  - `queue-complete <arxiv_id> --outcome completed|deferred|partial|cancelled`;
  - `status`;
- WIP=1 invariant: at most one active (`queued`/`active`) reproduction queue
  item; promoting another item is rejected until the active one is completed
  or withdrawn;
- changing a feedback action away from `promote_to_reproduction` withdraws its
  active queue item (recorded in events);
- `/formal/zh/digest/` shows per-card `用户反馈` and current
  `复现队列（WIP=1）`; initial file is empty (no fabricated user feedback);
- feedback does not launch reproduction, create claims, or change evidence.

D2 checkpoint: `docs/research/D2_FEEDBACK_CHECKPOINT_2026-12-15.md`.
D3 automatic scheduling remains paused.


## 12. D2.1 privacy and navigation correction (2026-12-15)

- Public C1 pages never display personal hardware details. The digest card
  label changed from `32GB 可行性` to `本地可行性`; the numeric field remains
  an internal triage scoring field only.
- The C1 public pages were scanned for `32GB`/`MBP` references and cleaned;
  automated test asserts the digest does not include `32GB`.
- Home page now has an explicit `每日文献初筛` section (latest batch id and
  count, button to `/formal/zh/digest/`), in addition to the auxiliary
  navigation and reading-guide callout links.
- Digest page explicitly states it shows only the latest triage batch, not
  all literature or all knowledge cards; the full knowledge-card archive is
  linked separately, and historical batches live in the research log.


## 13. D3 scheduler and operations status (2026-12-15)

Implemented and activated:

- launchd service `com.loomsci.daily-triage` installed at
  `~/Library/LaunchAgents/com.loomsci.daily-triage.plist`, loaded in
  `gui/501`, calendar trigger Hour=0 Minute=30 (00:30 local);
- `scripts/run_daily_triage.sh` now supports lock-based anti-overlap,
  `TRIAGE_DRY_RUN=1`, state file `var/logs/last_run.json`, and log file
  `var/logs/daily_triage.log`; dry-run completed successfully;
- operations runbook `docs/ops/DAILY_TRIAGE_OPERATIONS_v0.1.0.md`.

D3 does not launch heavy reproduction, create claims, auto-apply feedback, or
auto-generate Chinese translations. Translation overlay for a new batch
remains an agent/human step; missing overlay shows `中文译文待补`.
