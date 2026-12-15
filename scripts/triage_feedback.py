#!/usr/bin/env python3
"""Record human feedback on daily triage cards and manage the single-slot queue.

Actions: keep | defer | skip | promote_to_reproduction
The queue permits at most one active (queued/active) reproduction item at a
time. Recording feedback never launches reproduction.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FILE = ROOT / "library" / "triage" / "feedback.json"
CARDS = ROOT / "library" / "triage" / "cards"
ACTIONS = ("keep", "defer", "skip", "promote_to_reproduction")
ACTIVE = {"queued", "active"}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load(path: Path) -> dict[str, Any]:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {
        "schema": "loomsci.triage.feedback.v1",
        "updated_at": "",
        "feedback": {},
        "reproduction_queue": [],
        "events": [],
    }


def write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data["updated_at"] = now_iso()
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def card_batch(arxiv_id: str) -> str | None:
    card_path = CARDS / f"{arxiv_id}.json"
    if card_path.exists():
        card = json.loads(card_path.read_text(encoding="utf-8"))
        return card.get("batch_id")
    return None


def active_queue(data: dict[str, Any]) -> list[dict[str, Any]]:
    return [item for item in data.get("reproduction_queue", []) if item.get("status") in ACTIVE]


def set_feedback(args: argparse.Namespace) -> int:
    path = Path(args.file).resolve()
    data = load(path)
    arxiv_id = args.arxiv_id
    action = args.action
    feedback = data.setdefault("feedback", {})
    events = data.setdefault("events", [])
    queue = data.setdefault("reproduction_queue", [])
    timestamp = now_iso()
    current = feedback.get(arxiv_id, {})
    batch_id = args.batch or current.get("batch_id") or card_batch(arxiv_id)
    record = {
        "arxiv_id": arxiv_id,
        "action": action,
        "note": args.note or current.get("note", ""),
        "reviewer_type": args.reviewer_type,
        "reviewer_id": args.reviewer_id,
        "batch_id": batch_id,
        "updated_at": timestamp,
    }
    active = active_queue(data)
    active_other = [item for item in active if item.get("arxiv_id") != arxiv_id]
    if action == "promote_to_reproduction":
        if active_other:
            raise SystemExit(
                f"reproduction queue WIP=1: active item {active_other[0]['arxiv_id']} exists; "
                "complete or cancel it before promoting another item"
            )
        existing = next((item for item in queue if item.get("arxiv_id") == arxiv_id and item.get("status") in ACTIVE), None)
        if existing is None:
            item = {
                "arxiv_id": arxiv_id,
                "status": "queued",
                "promoted_at": timestamp,
                "batch_id": batch_id,
                "note": args.note or "",
            }
            queue.append(item)
            events.append({"event": "queue_promote", "at": timestamp, **item})
        else:
            existing["note"] = args.note or existing.get("note", "")
    else:
        for item in active:
            if item.get("arxiv_id") == arxiv_id:
                item["status"] = "withdrawn"
                item["closed_at"] = timestamp
                events.append({"event": "queue_withdraw", "at": timestamp, "arxiv_id": arxiv_id})
    feedback[arxiv_id] = record
    events.append({"event": "feedback", **record})
    write(path, data)
    print(f"feedback: {arxiv_id} -> {action}")
    if action == "promote_to_reproduction":
        print("queue: 1 active item (WIP=1); no reproduction was launched")
    return 0


def complete_queue(args: argparse.Namespace) -> int:
    path = Path(args.file).resolve()
    data = load(path)
    queue = data.setdefault("reproduction_queue", [])
    events = data.setdefault("events", [])
    timestamp = now_iso()
    found = False
    for item in queue:
        if item.get("arxiv_id") == args.arxiv_id and item.get("status") in ACTIVE:
            item["status"] = args.outcome
            item["closed_at"] = timestamp
            found = True
            events.append({"event": "queue_close", "at": timestamp, "arxiv_id": args.arxiv_id, "outcome": args.outcome})
            break
    if not found:
        raise SystemExit(f"no active queue item for {args.arxiv_id}")
    write(path, data)
    print(f"queue: {args.arxiv_id} -> {args.outcome}")
    return 0


def status(args: argparse.Namespace) -> int:
    data = load(Path(args.file).resolve())
    print(f"schema: {data.get('schema')}")
    print(f"updated_at: {data.get('updated_at')}")
    active = active_queue(data)
    print(f"active queue: {len(active)} (WIP=1)")
    for item in active:
        print(f"  {item.get('arxiv_id')} {item.get('status')} batch={item.get('batch_id')}")
    for arxiv_id, record in sorted(data.get("feedback", {}).items()):
        print(f"feedback: {arxiv_id} action={record.get('action')} reviewer={record.get('reviewer_type')}:{record.get('reviewer_id')}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default=str(DEFAULT_FILE))
    sub = parser.add_subparsers(dest="command", required=True)
    set_cmd = sub.add_parser("set")
    set_cmd.add_argument("arxiv_id")
    set_cmd.add_argument("action", choices=ACTIONS)
    set_cmd.add_argument("--note", default="")
    set_cmd.add_argument("--batch", default="")
    set_cmd.add_argument("--reviewer-type", default="human")
    set_cmd.add_argument("--reviewer-id", default="local-user")
    set_cmd.set_defaults(func=set_feedback)
    complete = sub.add_parser("queue-complete")
    complete.add_argument("arxiv_id")
    complete.add_argument("--outcome", choices=("completed", "deferred", "partial", "cancelled"), default="completed")
    complete.set_defaults(func=complete_queue)
    st = sub.add_parser("status")
    st.set_defaults(func=status)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
