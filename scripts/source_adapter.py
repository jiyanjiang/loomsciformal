#!/usr/bin/env python3
"""Resolve a source record from local arXiv metadata and optional OpenAlex.

The adapter is read-only. It writes a source card under library/sources/ and is
not part of the formal verification gate.

Example:

  python3 scripts/source_adapter.py \
    --arxiv 1410.5322 \
    --doi 10.1016/j.physa.2014.09.042 \
    --source-id wojtkiewicz-skolasinski-2014
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def fetch_local_arxiv(arxiv_id: str, db_path: Path) -> dict[str, Any]:
    try:
        import duckdb
    except ImportError as exc:
        raise SystemExit("duckdb is required for local arXiv lookup") from exc
    if not db_path.exists():
        raise SystemExit(f"local arXiv database not found: {db_path}")
    con = duckdb.connect(str(db_path), read_only=True)
    row = con.execute(
        """
        select arxiv_id,title,authors,abstract,submission_date,year,doi,license,comments,"journal-ref"
        from papers where arxiv_id = ? limit 1
        """,
        [arxiv_id],
    ).fetchone()
    if row is None:
        raise SystemExit(f"arXiv id not found in local corpus: {arxiv_id}")
    keys = ["arxiv_id", "title", "authors", "abstract", "submission_date", "year", "doi", "license", "comments", "journal_ref"]
    return dict(zip(keys, row))


def fetch_openalex(doi: str) -> dict[str, Any] | None:
    url = "https://api.openalex.org/works/" + urllib.parse.quote(f"https://doi.org/{doi}", safe="")
    request = urllib.request.Request(url, headers={"User-Agent": "LoomSciFormal/0.1 (source adapter)"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arxiv", required=True, help="arXiv identifier")
    parser.add_argument("--doi", help="DOI to enrich via OpenAlex")
    parser.add_argument("--source-id", required=True)
    parser.add_argument(
        "--db",
        type=Path,
        default=Path(os.environ.get("SCI365_DB", str(Path.home() / "Downloads/sci365/data/sci365.duckdb"))),
    )
    parser.add_argument("--out", type=Path, help="output path (default: library/sources/<source_id>.json)")
    args = parser.parse_args()

    local = fetch_local_arxiv(args.arxiv, args.db)
    openalex = fetch_openalex(args.doi) if args.doi else None
    authors = local["authors"] or ""
    source = {
        "schema": "loomsci.source.v1",
        "source_id": args.source_id,
        "title": local["title"],
        "authors": [author.strip() for author in authors.replace(" and ", ",").split(",") if author.strip()],
        "year": int(local["year"]) if local["year"] else 0,
        "source_type": "paper",
        "url": f"https://arxiv.org/abs/{args.arxiv}",
        "identifiers": {
            "arxiv_id": args.arxiv,
            **({"doi": args.doi or local["doi"]} if (args.doi or local["doi"]) else {}),
            **({"openalex_id": openalex["id"]} if openalex and openalex.get("id") else {}),
        },
        "license": local["license"] or "",
        "abstract": (local["abstract"] or "").strip(),
        "local_corpus": {
            "corpus": "sci365",
            "record_id": args.arxiv,
            "snapshot": str(args.db),
        },
        "review_status": "pending",
        "notes": "Resolved from local arXiv metadata; OpenAlex enrichment is optional. Source review remains pending.",
    }
    output = args.out or (ROOT / "library" / "sources" / f"{args.source_id}.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
