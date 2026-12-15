# Daily preprint triage — design proposal v0.1.0

Date: 2026-12-15
Status: draft proposal (not yet wired into automation or public site)
Owner: project scope owner + agent/operator

## 1. Purpose

Use the local arXiv metadata corpus to read/triage 3-5 new preprints per day as
a **reading assistant** for the user. The output is a small structured reading
digest, not automatic full reproduction and not automatic admission into the
public knowledge base.

```text
arXiv corpus -> daily 3-5 triage cards -> digest -> user picks
             -> (optional) gate -> knowledge cards / reproduction
```

## 2. Scope

Daily triage is for breadth. Most daily candidates should stay in the research
log or be marked `defer_for_base` / `exercise_only`. Only gate-passing,
resource-feasible targets enter reproduction. Full reproduction remains a
separate bounded task; it is not expected 3-5 times per day.

## 3. Daily batch pipeline

1. **Select**
   - query local arxiv_delta parquet corpus (preferred; no need to update every
     day if corpus already has enough unread records);
   - filter `record_kind='new'`, categories `cond-mat.str-el`,
     `cond-mat.stat-mech`, `cond-mat.mes-hall`, `cond-mat.supr-con`,
     `cond-mat.mtrl-sci`;
   - exclude arXiv IDs already in sources, claims, candidates, or triage logs;
   - select 3-5 items using topic fit + target clarity + compute feasibility
     (MBP 32GB) scoring.

2. **Fetch/read**
   - for each selected ID, fetch PDF sequentially with a pause, extract text;
   - record arXiv ID, version, title, authors, date, categories, PDF SHA-256.

3. **Triage card**
   Each item gets a compact structured record:

```text
triage_id
arxiv_id
title / authors / date / categories / version
one_sentence_problem
main_claim
model_or_method
key_target_or_equation_figure
novelty_vs_library
compute_feasibility_32gb
missing_standard_cards
gate_recommendation: library_entry | footnote | knowledge_card |
                     defer_for_base | exercise_only | note_only
confidence: high | medium | low
reviewer: agent id/runtime, report path/hash if a review event is made
```

4. **Digest**
   - daily digest markdown/JSON with 3-5 triage cards;
   - top section: "today's 3-5 papers in one screen" with claim, why relevant,
     gate recommendation, compute cost;
   - a batch record with query, window, dedupe set, dates, and reviewer runtime.

5. **User interaction**
   - user reads digest and marks each item: `keep`, `defer`, `skip`, or
     `reproduce_next`;
   - only `reproduce_next` enters the readiness gate and bounded reproduction
     planning;
   - feedback can adjust future query/keyword weights.

6. **Summary surfaces**
   - `Today's digest`: ephemeral, per-day batch (low-visibility research log);
   - `Knowledge cards archive`: durable standard concepts at 30/page;
   - `Numerical evidence`: claims/runs/reproductions;
   - `Textbook chapters`: systematic learning spine.

## 4. Interaction contract

- Every daily batch has one stable ID (`triage-YYYY-MM-DD-01`), one digest file,
  and 3-5 item files with hashes.
- The homepage links to the durable archive; the daily digest is linked from a
  "today's reading" entry once implemented.
- The user can always override gate/priority; human feedback is recorded, not
  inferred.
- LLM triage is continuous and recorded; no separate human sign-off per item.

## 5. Checkpoint and stop rules

- Daily batch size: 3-5 items; never silently expand to 50.
- Stop after the digest is written; reproduction is a separate task.
- If PDF fetch fails, record metadata-only triage and move on.
- If corpus has fewer than 3 unseen eligible records, report the shortfall
  rather than scanning unrelated categories.
- Each batch records compute/time budget and does not run heavy reproduction
  by default.

## 6. Implementation phases

- **D0 (proposed next):** batch JSON schema + `library/triage/batches/` +
  `docs/research/triage/YYYY-MM-DD.md` + local script for 3-5 cards.
- **D1:** add C1 "今日文献" digest page linked from home.
- **D2:** user feedback file/issue workflow and query-weight tuning.
- **D3 (only if needed):** scheduled runner; manual trigger first.
