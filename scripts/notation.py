#!/usr/bin/env python3
"""Minimal notation mother-system utilities for LoomSci Formal.

Notation is the semantic/type system of the library. This CLI validates the
mother registry, shows symbols, compares immutable versions, and reports
content occurrences for migration impact.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
NOTATION = ROOT / "library" / "notation"
MOTHER = NOTATION / "mother"
VERSIONS = MOTHER / "versions"

REQUIRED_SYMBOL_FIELDS = {
    "symbol_id",
    "latex",
    "meaning",
    "kind",
    "dimension",
    "display_unit",
    "unit_conventions",
    "scope",
    "domain",
    "status",
    "introduced_in",
    "source_refs",
    "aliases",
}
VALID_STATUS = {"provisional", "active", "deprecated"}
VALID_KIND = {"operator", "state", "parameter", "field", "index", "space"}
DIM_BASIS = ["M", "L", "T", "I", "Theta", "N"]


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def current_version() -> str:
    return str(load(MOTHER / "current.json")["version"])


def load_version(version: str) -> dict[str, Any]:
    return load(VERSIONS / f"{version}.json")


def current_registry() -> dict[str, Any]:
    return load_version(current_version())


def validate_registry(registry: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if registry.get("schema") != "loomsci.notation.mother.v1":
        errors.append("invalid schema")
    if registry.get("dimension_basis") != DIM_BASIS:
        errors.append(f"dimension_basis must be {DIM_BASIS}")
    symbols = registry.get("symbols")
    if not isinstance(symbols, list) or not symbols:
        errors.append("symbols must be a non-empty list")
        return errors
    seen_ids: set[str] = set()
    seen_latex: dict[str, str] = {}
    for index, symbol in enumerate(symbols):
        label = symbol.get("symbol_id", f"symbols[{index}]")
        missing = REQUIRED_SYMBOL_FIELDS - set(symbol)
        if missing:
            errors.append(f"{label}: missing fields {sorted(missing)}")
            continue
        if symbol["symbol_id"] in seen_ids:
            errors.append(f"{label}: duplicate symbol_id")
        seen_ids.add(symbol["symbol_id"])
        if symbol["status"] not in VALID_STATUS:
            errors.append(f"{label}: invalid status {symbol['status']!r}")
        if symbol["kind"] not in VALID_KIND:
            errors.append(f"{label}: invalid kind {symbol['kind']!r}")
        dim = symbol["dimension"]
        if not isinstance(dim, dict) or set(dim) != set(DIM_BASIS):
            errors.append(f"{label}: dimension must have keys {DIM_BASIS}")
        elif any(not isinstance(dim[k], int) for k in DIM_BASIS):
            errors.append(f"{label}: dimension exponents must be integers")
        if symbol["status"] != "deprecated":
            latex = str(symbol["latex"])
            if latex in seen_latex:
                errors.append(
                    f"{label}: active latex {latex!r} also used by {seen_latex[latex]}"
                )
            seen_latex[latex] = str(symbol["symbol_id"])
    return errors


def validate() -> tuple[bool, list[str]]:
    errors: list[str] = []
    try:
        current = load(MOTHER / "current.json")
        version = str(current["version"])
        registry = load_version(version)
    except Exception as exc:  # noqa: BLE001
        return False, [f"cannot load mother registry: {exc}"]
    errors.extend(validate_registry(registry))
    if registry.get("version") != version:
        errors.append("current.json version does not match registry version")
    for path in sorted((NOTATION / "subsystems").glob("*.json")):
        if path.name == "_template.json":
            continue
        try:
            load(path)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"invalid subsystem {path}: {exc}")
    for path in sorted((NOTATION / "fusions").glob("*.json")):
        if path.name == "_template.json":
            continue
        try:
            load(path)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"invalid fusion {path}: {exc}")
    events = MOTHER / "events.jsonl"
    if events.exists():
        for line_no, line in enumerate(events.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                load_json_line = json.loads(line)
                if "event" not in load_json_line:
                    errors.append(f"events.jsonl:{line_no}: missing event")
            except Exception as exc:  # noqa: BLE001
                errors.append(f"events.jsonl:{line_no}: {exc}")
    return not errors, errors


def diff_versions(left: str, right: str) -> dict[str, Any]:
    a = {s["symbol_id"]: s for s in load_version(left)["symbols"]}
    b = {s["symbol_id"]: s for s in load_version(right)["symbols"]}
    added = sorted(set(b) - set(a))
    removed = sorted(set(a) - set(b))
    changed: dict[str, dict[str, Any]] = {}
    for sid in sorted(set(a) & set(b)):
        if a[sid] != b[sid]:
            changed[sid] = {
                key: {"before": a[sid].get(key), "after": b[sid].get(key)}
                for key in sorted(set(a[sid]) | set(b[sid]))
                if a[sid].get(key) != b[sid].get(key)
            }
    return {"from": left, "to": right, "added": added, "removed": removed, "changed": changed}


def search_roots() -> list[Path]:
    return [ROOT / "content", ROOT / "library", ROOT / "docs"]


def impact(symbol_id: str) -> dict[str, Any]:
    symbol = next(
        (s for s in current_registry()["symbols"] if s["symbol_id"] == symbol_id),
        None,
    )
    if symbol is None:
        raise SystemExit(f"symbol not found: {symbol_id}")
    needle = str(symbol["latex"])
    hits: dict[str, int] = {}
    for root in search_roots():
        if not root.exists():
            continue
        for path in sorted(root.rglob("*")):
            if not path.is_file() or path.suffix not in {".md", ".json", ".jsonl"}:
                continue
            if path == MOTHER / "versions" / f"{current_version()}.json":
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            count = text.count(needle)
            if count:
                hits[str(path.relative_to(ROOT))] = count
    return {
        "symbol_id": symbol_id,
        "latex": needle,
        "notation_version": current_version(),
        "files": hits,
        "total_occurrences": sum(hits.values()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("check")
    show = sub.add_parser("show")
    show.add_argument("symbol_id", nargs="?")
    diff = sub.add_parser("diff")
    diff.add_argument("left")
    diff.add_argument("right")
    impact_cmd = sub.add_parser("impact")
    impact_cmd.add_argument("symbol_id")
    args = parser.parse_args()

    if args.command in {"validate", "check"}:
        ok, errors = validate()
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
        print(f"notation validation: {'passed' if ok else 'failed'} (version {current_version()})")
        return 0 if ok else 1
    if args.command == "show":
        if args.symbol_id:
            symbol = next(
                (s for s in current_registry()["symbols"] if s["symbol_id"] == args.symbol_id),
                None,
            )
            if symbol is None:
                raise SystemExit(f"symbol not found: {args.symbol_id}")
            print(json.dumps(symbol, ensure_ascii=False, indent=2, sort_keys=True))
        else:
            print(json.dumps(current_registry(), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    if args.command == "diff":
        print(json.dumps(diff_versions(args.left, args.right), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    if args.command == "impact":
        print(json.dumps(impact(args.symbol_id), ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
