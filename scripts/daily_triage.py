#!/usr/bin/env python3
"""D0 daily preprint triage: select 3-5 local arXiv records and write triage cards.

Reads the local arxiv_delta parquet shards directly (duckdb required), excludes
known papers/cards, scores candidates for analytic / small-DMRG / Lean-friendly
targets under the 32GB profile, and writes:
  - library/triage/batches/<batch_id>.json
  - library/triage/cards/<arxiv_id>.json
  - docs/research/triage/<date>.md
No heavy reproduction is launched. This is metadata/abstract triage only.
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TRIAGE = ROOT / "library" / "triage"
BATCHES = TRIAGE / "batches"
CARDS = TRIAGE / "cards"
DIGESTS = ROOT / "docs" / "research" / "triage"
DEFAULT_CORPUS = Path(os.environ.get("TRIAGE_CORPUS", "/Users/jiyanjiang/Loom_Projects/loomsciformal_data/arxiv_delta"))

CATEGORIES = (
    "cond-mat.str-el",
    "cond-mat.stat-mech",
    "cond-mat.mes-hall",
    "cond-mat.supr-con",
    "cond-mat.mtrl-sci",
)

ANALYTIC_TERMS = {
    "exact solution": 5, "exact solutions": 5, "closed form": 5,
    "closed-form": 5, "exact diagonalization": 4, "transfer matrix": 5,
    "transfer-matrix": 5, "tight-binding": 4, "tight binding": 4,
    "su-schrieffer-heeger": 5, "ssh": 4, "bethe ansatz": 5,
    "analytic": 3, "analytical": 3, "exact": 2, "scaling": 3,
    "finite-size scaling": 4, "finite size scaling": 4, "zero mode": 4,
    "zero modes": 4, "zero-energy": 3, "chern": 3, "berry": 3,
    "floquet": 3, "magnon": 3, "magnons": 3, "localization": 2,
    "entanglement": 2, "dimer": 2, "kitaev": 3, "spin chain": 4,
    "heisenberg": 3, "ising": 2, "topological": 1,
}
DMRG_TERMS = {
    "dmrg": 5, "density matrix renormalization": 5, "mps": 4,
    "matrix product state": 4, "matrix product states": 4,
    "tensor network": 4, "tenpy": 3, "finite-system": 2,
}
LEAN_TERMS = {
    "theorem": 3, "proof": 3, "exact formula": 4, "closed-form expression": 4,
    "rigorous": 3, "algebraic": 2, "symbolic": 3,
}
HEAVY_TERMS = {
    "quantum monte carlo": 6, "variational monte carlo": 6, "vmc": 5,
    "neural network": 5, "machine learning": 5, "deep learning": 5,
    "experiment": 4, "experimental": 4, "monolayer": 4, "2d material": 4,
    "heterostructure": 4, "first-principles": 4, "density functional": 4,
    "ab initio": 4, "large-scale": 3, "gpu": 3,
    "polymer": 6, "biological": 5, "protein": 5, "social": 5,
    "financial": 5, "ecological": 5, "traffic": 5,
}
POSITIVE_TITLE_TERMS = {
    "exact": 3, "analytic": 3, "analytical": 3, "zero modes": 3,
    "zero mode": 3, "ssh": 3, "su-schrieffer-heeger": 3, "kitaev": 2,
    "floquet": 2, "spin-1": 2, "spin chain": 2, "localization": 2,
    "finite-size": 2, "scaling": 2, "dmrg": 2, "tensor network": 2,
    "magnon": 2, "chern": 2, "fermion": 1, "ising": 1,
}


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_seen() -> set[str]:
    seen: set[str] = set()
    exclusions = TRIAGE / "exclusions.json"
    if exclusions.exists():
        seen.update(str(x) for x in read_json(exclusions).get("arxiv_ids", []))
    for path in sorted((ROOT / "library" / "sources").glob("*.json")):
        source = read_json(path)
        arxiv_id = (source.get("identifiers") or {}).get("arxiv_id")
        if arxiv_id:
            seen.add(str(arxiv_id))
    for path in sorted(CARDS.glob("*.json")):
        card = read_json(path)
        if card.get("arxiv_id"):
            seen.add(str(card["arxiv_id"]))
    for path in sorted(BATCHES.glob("*.json")):
        batch = read_json(path)
        for item in batch.get("items", []):
            if item.get("arxiv_id"):
                seen.add(str(item["arxiv_id"]))
    return seen


def contains_terms(text: str, terms: dict[str, int]) -> dict[str, int]:
    hits: dict[str, int] = {}
    for term, weight in terms.items():
        if term in text:
            hits[term] = weight
    return hits


def score_record(title: str, abstract: str) -> dict[str, Any]:
    title_l = title.lower()
    text_l = f"{title} {abstract}".lower()
    analytic_hits = contains_terms(text_l, ANALYTIC_TERMS)
    dmrg_hits = contains_terms(text_l, DMRG_TERMS)
    lean_hits = contains_terms(text_l, LEAN_TERMS)
    heavy_hits = contains_terms(text_l, HEAVY_TERMS)
    title_hits = contains_terms(title_l, POSITIVE_TITLE_TERMS)
    score = (
        sum(analytic_hits.values())
        + sum(dmrg_hits.values())
        + min(4, sum(lean_hits.values()))
        + sum(title_hits.values())
        - sum(heavy_hits.values())
    )
    if sum(analytic_hits.values()) >= 6 and sum(analytic_hits.values()) >= sum(dmrg_hits.values()):
        lane = "analytic"
    elif sum(dmrg_hits.values()) >= 4 and sum(heavy_hits.values()) <= 4:
        lane = "small_dmrg"
    elif sum(lean_hits.values()) >= 3 or any(term in title_l for term in ("exactly solvable", "exact formula", "algebraic")):
        lane = "lean"
    else:
        lane = "defer"
    if lane == "analytic":
        feasibility = "high"
    elif lane == "small_dmrg":
        feasibility = "medium"
    elif lane == "lean":
        feasibility = "high"
    else:
        feasibility = "low"
    if lane == "analytic" and score >= 10:
        gate = "footnote"
    elif lane in {"small_dmrg", "lean"}:
        gate = "defer_for_base"
    else:
        gate = "exercise_only"
    return {
        "score": int(score),
        "recommended_lane": lane,
        "compute_feasibility_32gb": feasibility,
        "gate_recommendation": gate,
        "confidence": "low",
        "keyword_hits": {
            "analytic": analytic_hits,
            "dmrg": dmrg_hits,
            "lean": lean_hits,
            "heavy": heavy_hits,
            "title": title_hits,
        },
    }


def first_sentences(abstract: str, max_sentences: int = 2, max_chars: int = 520) -> str:
    text = re.sub(r"\s+", " ", (abstract or "").strip())
    sentences = re.split(r"(?<=[.!?])\s+", text)
    result = " ".join(sentences[:max_sentences]).strip()
    return result[: max_chars - 1].rstrip() + "…" if len(result) > max_chars else result


def fetch_rows(corpus: Path, since: str, seen: set[str], limit: int) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    try:
        import duckdb
    except ImportError as exc:
        raise SystemExit("duckdb is required for daily triage; run with a Python environment that has duckdb (e.g. loomsciformal_data/.venv)") from exc
    files = sorted(glob.glob(str(corpus / "dt=*" / "part-0000.parquet")))
    if not files:
        raise SystemExit(f"no parquet shards found under {corpus}")
    con = duckdb.connect()
    src = f"read_parquet({files!r})"
    category_sql = " OR ".join("categories LIKE ?" for _ in CATEGORIES)
    rows = con.execute(
        f"""
        SELECT arxiv_id, title, abstract, authors, categories,
               submission_date, datestamp, record_kind
        FROM {src}
        WHERE record_kind = 'new'
          AND submission_date >= CAST(? AS DATE)
          AND ({category_sql})
        """,
        [since, *[f"%{category}%" for category in CATEGORIES]],
    ).fetchall()
    snapshot = con.execute(
        f"SELECT COUNT(*), MAX(datestamp), MAX(submission_date) FROM {src}"
    ).fetchone()
    con.close()
    candidates: list[dict[str, Any]] = []
    for row in rows:
        arxiv_id, title, abstract, authors, categories, submission_date, datestamp, record_kind = row
        if str(arxiv_id) in seen:
            continue
        title_text = str(title or "")
        abstract_text = str(abstract or "")
        scored = score_record(title_text, abstract_text)
        if not str(categories or "").startswith("cond-mat"):
            scored["score"] -= 4
            scored["keyword_hits"]["domain_penalty"] = -4
        scored.update(
            {
                "arxiv_id": str(arxiv_id),
                "title": title_text,
                "authors": [a.strip() for a in str(authors or "").replace(" and ", ",").split(",") if a.strip()],
                "categories": str(categories or ""),
                "submission_date": str(submission_date),
                "datestamp": str(datestamp),
                "record_kind": str(record_kind),
                "abstract_excerpt": first_sentences(abstract_text, max_sentences=3, max_chars=700),
                "one_sentence_problem": first_sentences(abstract_text, max_sentences=1, max_chars=260),
                "main_claim": first_sentences(abstract_text, max_sentences=2, max_chars=520),
            }
        )
        candidates.append(scored)
    candidates.sort(
        key=lambda item: (item["score"], item["submission_date"], item["arxiv_id"]),
        reverse=True,
    )
    metadata = {
        "corpus": str(corpus),
        "parquet_shards": len(files),
        "corpus_rows": int(snapshot[0]),
        "max_datestamp": str(snapshot[1]),
        "max_submission_date": str(snapshot[2]),
        "since": since,
        "eligible_rows_after_category_and_since": len(rows),
        "seen_excluded": len(seen),
    }
    return candidates[:limit], metadata


def batch_sequence(day: str) -> int:
    existing = sorted(BATCHES.glob(f"triage-{day}-*.json"))
    return len(existing) + 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS)
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--since", default="2026-10-15")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--dry-run", action="store_true", help="select and print without writing batch/cards/digest")
    args = parser.parse_args()
    if not 3 <= args.limit <= 5:
        raise SystemExit("--limit must be between 3 and 5 for daily triage")
    seen = load_seen()
    selected, metadata = fetch_rows(args.corpus, args.since, seen, args.limit)
    if len(selected) < args.limit:
        print(f"warning: only {len(selected)} unseen candidates available", file=sys.stderr)
    if args.dry_run:
        print(f"dry-run: would select {len(selected)} items for {args.date} (no files written)")
        for item in selected:
            print(f"  {item['arxiv_id']}  score={item['score']} lane={item['recommended_lane']} gate={item['gate_recommendation']} | {item['title']}")
        return 0
    seq = batch_sequence(args.date)
    batch_id = f"triage-{args.date}-{seq:02d}"
    cards = []
    for item in selected:
        card = {
            "schema": "loomsci.triage.card.v1",
            "triage_id": f"{batch_id}-{item['arxiv_id']}",
            "batch_id": batch_id,
            "arxiv_id": item["arxiv_id"],
            "title": item["title"],
            "authors": item["authors"],
            "categories": item["categories"],
            "submission_date": item["submission_date"],
            "datestamp": item["datestamp"],
            "one_sentence_problem": item["one_sentence_problem"],
            "main_claim": item["main_claim"],
            "abstract_excerpt": item["abstract_excerpt"],
            "model_or_method": "metadata/abstract-only triage; deep read pending",
            "key_target_or_equation_figure": "pending deep read",
            "recommended_lane": item["recommended_lane"],
            "compute_feasibility_32gb": item["compute_feasibility_32gb"],
            "missing_standard_cards": [],
            "gate_recommendation": item["gate_recommendation"],
            "confidence": item["confidence"],
            "score": item["score"],
            "keyword_hits": item["keyword_hits"],
            "reviewer_type": "agent",
            "reviewer_id": "daily-triage-heuristic",
            "reviewer_runtime": "D0-heuristic-v0.1",
            "pdf_status": "not_fetched",
            "deep_read_status": "pending",
            "notes": "D0 metadata/abstract-only triage. PDF fetch and LLM deep reading are separate follow-up steps.",
        }
        cards.append(card)
        write_json(CARDS / f"{card['arxiv_id']}.json", card)
    top_pick = None
    for card in cards:
        if card["recommended_lane"] == "analytic" and card["gate_recommendation"] in {"footnote", "library_entry"}:
            top_pick = card["arxiv_id"]
            break
    if top_pick is None and cards:
        top_pick = cards[0]["arxiv_id"]
    batch = {
        "schema": "loomsci.triage.batch.v1",
        "batch_id": batch_id,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "query": {
            "record_kind": "new",
            "categories": list(CATEGORIES),
            "since": args.since,
            "limit": args.limit,
            "selection": "score desc, submission_date desc, arxiv_id desc",
        },
        "corpus_snapshot": metadata,
        "items": cards,
        "top_pick": top_pick,
        "promotion_rule": "at most 1 top pick may be promoted to the reproduction queue; no automatic reproduction is launched",
        "reviewer_type": "agent",
        "reviewer_id": "daily-triage-heuristic",
        "reviewer_runtime": "D0-heuristic-v0.1",
    }
    batch_path = BATCHES / f"{batch_id}.json"
    write_json(batch_path, batch)
    index_path = TRIAGE / "index.json"
    if index_path.exists():
        index = read_json(index_path)
    else:
        index = {"schema": "loomsci.triage.index.v1", "batches": [], "updated_at": ""}
    index["batches"] = sorted(set(index.get("batches", [])) | {str(batch_path.relative_to(ROOT))})
    index["updated_at"] = datetime.now(timezone.utc).isoformat()
    write_json(index_path, index)
    DIGESTS.mkdir(parents=True, exist_ok=True)
    digest_path = DIGESTS / f"{args.date}.md"
    digest = [
        f"# Daily preprint triage — {args.date}",
        "",
        f"Batch: `{batch_id}`",
        f"Corpus snapshot: `max datestamp {metadata['max_datestamp']}`, `max submission {metadata['max_submission_date']}`",
        f"Selected: {len(cards)} (metadata/abstract-only D0 triage; no reproduction launched)",
        f"Top pick: `{top_pick or 'none'}`",
        "",
    ]
    for index_num, card in enumerate(cards, 1):
        digest += [
            f"## {index_num}. {card['title']}",
            "",
            f"- arXiv: [{card['arxiv_id']}](https://arxiv.org/abs/{card['arxiv_id']})",
            f"- Authors: {', '.join(card['authors']) or 'n/a'}",
            f"- Date/categories: {card['submission_date']} · {card['categories']}",
            f"- Score: {card['score']} · lane: `{card['recommended_lane']}` · 32GB feasibility: `{card['compute_feasibility_32gb']}`",
            f"- Gate suggestion: `{card['gate_recommendation']}`",
            f"- Problem: {card['one_sentence_problem']}",
            f"- Claim / excerpt: {card['main_claim']}",
            f"- Deep read: `pending` · PDF: `not_fetched`",
            "",
        ]
    digest.append("## User action\n\n```text\nkeep / defer / skip / promote_to_reproduction\n```\n")
    digest_path.write_text("\n".join(digest), encoding="utf-8")
    print(f"batch: {batch_path.relative_to(ROOT)}")
    print(f"cards: {len(cards)}")
    print(f"digest: {digest_path.relative_to(ROOT)}")
    print(f"top_pick: {top_pick}")
    for card in cards:
        print(f"  {card['arxiv_id']}  score={card['score']} lane={card['recommended_lane']} gate={card['gate_recommendation']} | {card['title']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
