#!/usr/bin/env python3
"""Agent-first source review workflow.

The reviewer is explicit in every record. An agent review is recorded as
reviewer_type=agent, never as a human review.

Commands:
    list
    checklist <source_id>
    sign <source_id> --reviewer Alice --type agent --scope target
         --decision passed --target "Table II" --report <path>
    status [source_id]
    claim-status <claim_id>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "library"
SOURCES = LIBRARY / "sources"
CLAIMS = LIBRARY / "claims"
REVIEWS = LIBRARY / "source_reviews"
DB = ROOT / "var" / "fact_layer.sqlite"


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_path(source_id: str) -> Path:
    return SOURCES / f"{source_id}.json"


def connect() -> sqlite3.Connection | None:
    if not DB.exists():
        return None
    connection = sqlite3.connect(str(DB))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def cmd_list() -> int:
    for path in sorted(REVIEWS.glob("*.json")):
        review = load(path)
        print(
            f"{review['source_id']:40s} {review['decision']:8s} "
            f"{review['reviewer_type']:6s} {review['reviewer_id']:10s} "
            f"{review['target']}"
        )
    return 0


def cmd_checklist(source_id: str) -> int:
    path = source_path(source_id)
    if not path.exists():
        raise SystemExit(f"source card not found: {path}")
    source = load(path)
    print(json.dumps(
        {
            "source_id": source_id,
            "title": source.get("title"),
            "authors": source.get("authors", []),
            "year": source.get("year"),
            "url": source.get("url"),
            "identifiers": source.get("identifiers", {}),
            "technical_audit": source.get("technical_audit"),
            "review_status": source.get("review_status", "pending"),
            "reviewer_type": source.get("reviewer_type"),
            "reviewer_id": source.get("reviewer_id"),
            "target": "fill in the exact table/figure/equation",
            "checklist": {
                "metadata": "confirm",
                "target": "confirm",
                "values": "confirm",
                "scope": "confirm",
            },
        },
        ensure_ascii=False,
        indent=2,
        sort_keys=True,
    ))
    return 0


def cmd_sign(args: argparse.Namespace) -> int:
    source_path_ = source_path(args.source_id)
    if not source_path_.exists():
        raise SystemExit(f"source card not found: {source_path_}")
    report_path = Path(args.report)
    if not report_path.is_absolute():
        report_path = ROOT / report_path
    if not report_path.exists():
        raise SystemExit(f"review report not found: {report_path}")
    day = args.date or date.today().isoformat()
    reviewer_slug = args.reviewer.lower().replace(" ", "-")
    review_id = f"review-{args.source_id}-{day}-{reviewer_slug}"
    review = {
        "schema": "loomsci.source_review.v1",
        "review_id": review_id,
        "source_id": args.source_id,
        "reviewer_type": args.type,
        "reviewer_id": args.reviewer,
        "reviewer_runtime": args.runtime,
        "review_scope": args.scope,
        "decision": args.decision,
        "target": args.target,
        "checklist": {
            "metadata": "passed",
            "target": "passed",
            "values": "passed",
            "scope": "passed",
        },
        "notes": args.notes or "",
        "evidence_ref": args.evidence or "",
        "report_path": str(report_path.relative_to(ROOT)),
        "report_sha256": sha256(report_path),
        "created_at": f"{day}T00:00:00Z",
    }
    write(REVIEWS / f"{review_id}.json", review)

    source = load(source_path_)
    source["review_status"] = {
        "passed": "reviewed",
        "flagged": "flagged",
        "pending": "pending",
    }[args.decision]
    source["reviewer_type"] = args.type
    source["reviewer_id"] = args.reviewer
    source["reviewer_runtime"] = args.runtime
    source["reviewed_at"] = review["created_at"]
    source["review_scope"] = args.scope
    source["review_report"] = review["report_path"]
    source["review_report_sha256"] = review["report_sha256"]
    write(source_card := source_path_, source)
    print(f"review: {REVIEWS / f'{review_id}.json'}")
    print(f"source: {source_card}")
    print(f"report_sha256: {review['report_sha256']}")
    print("next: python3 scripts/fact_db.py import --replace")
    return 0


def cmd_status(source_id: str | None) -> int:
    connection = connect()
    if not connection:
        raise SystemExit("database not found; run fact_db.py init/import first")
    try:
        query = "SELECT * FROM source_reviews"
        params: tuple[Any, ...] = ()
        if source_id:
            query += " WHERE source_id=?"
            params = (source_id,)
        query += " ORDER BY source_id, created_at DESC"
        for row in connection.execute(query, params):
            print(
                f"{row['source_id']:40s} {row['decision']:8s} "
                f"{row['reviewer_type']:6s} {row['reviewer_id']:10s} "
                f"{row['review_scope']:10s} {row['target']}"
            )
        return 0
    finally:
        connection.close()


def cmd_claim_status(claim_id: str) -> int:
    connection = connect()
    if not connection:
        raise SystemExit("database not found; run fact_db.py init/import first")
    try:
        claim = connection.execute(
            "SELECT claim_id, source_review_status FROM numerical_claims WHERE claim_id=?",
            (claim_id,),
        ).fetchone()
        if not claim:
            raise SystemExit(f"claim not found: {claim_id}")
        print(f"claim: {claim_id}")
        print(f"source_review_status: {claim['source_review_status']}")
        rows = connection.execute(
            "SELECT s.source_id, s.review_scope, r.decision, r.reviewer_type, r.reviewer_id, r.target "
            "FROM source_refs s LEFT JOIN source_reviews r ON r.source_id=s.source_id "
            "WHERE s.owner_type='numerical_claim' AND s.owner_id=? "
            "ORDER BY s.review_scope, s.order_index",
            (claim_id,),
        ).fetchall()
        for row in rows:
            print(
                f"  {row['review_scope']:10s} {row['source_id']:40s} "
                f"{(row['decision'] or 'pending'):8s} "
                f"{row['reviewer_type'] or ''} {row['reviewer_id'] or ''}"
            )
        return 0
    finally:
        connection.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    checklist = sub.add_parser("checklist")
    checklist.add_argument("source_id")
    sign = sub.add_parser("sign")
    sign.add_argument("source_id")
    sign.add_argument("--reviewer", required=True)
    sign.add_argument("--type", choices=("agent", "human"), required=True)
    sign.add_argument("--scope", choices=("target", "method", "background"), required=True)
    sign.add_argument("--decision", choices=("passed", "flagged", "pending"), required=True)
    sign.add_argument("--target", required=True)
    sign.add_argument("--report", required=True)
    sign.add_argument("--runtime", default="")
    sign.add_argument("--evidence", default="")
    sign.add_argument("--notes", default="")
    sign.add_argument("--date", default="")
    status = sub.add_parser("status")
    status.add_argument("source_id", nargs="?")
    claim_status = sub.add_parser("claim-status")
    claim_status.add_argument("claim_id")
    args = parser.parse_args()
    if args.command == "list":
        return cmd_list()
    if args.command == "checklist":
        return cmd_checklist(args.source_id)
    if args.command == "sign":
        return cmd_sign(args)
    if args.command == "status":
        return cmd_status(args.source_id)
    if args.command == "claim-status":
        return cmd_claim_status(args.claim_id)
    raise SystemExit("unknown command")


if __name__ == "__main__":
    raise SystemExit(main())
