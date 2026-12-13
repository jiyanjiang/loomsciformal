#!/usr/bin/env python3
"""Build the English agent edition of LoomSci Formal.

The English Markdown chapter is the canonical prose source. Mechanism cards
are sidecar JSON records with typed interfaces, domains, laws, statuses, and
composition edges. This script validates and exports both.

No third-party dependencies are required.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONTENT_EN = ROOT / "content" / "en"
DATA_EN = ROOT / "data" / "en"

VALID_FORMAL_STATUS = {"unstated", "statement_review", "proof_open", "proved"}
VALID_STATEMENT_AUDIT = {"pending", "passed", "flagged"}
VALID_TRANSLATION_STATUS = {"source", "draft", "reviewed", "published", "stale"}
VALID_SOURCE_REVIEW = {"pending", "reviewed", "flagged"}
VALID_NUMERICAL_STATUS = {"not_run", "passed", "failed", "not_applicable"}
VALID_EVIDENCE_STATUS = {"open", "partial", "supported", "confirmed"}
VALID_COMPOSITION_STATUS = {"none", "candidate", "typed", "verified"}
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")


class BuildError(RuntimeError):
    pass


def parse_scalar(value: str) -> Any:
    value = value.strip()
    if value == "":
        return ""
    if value == "null":
        return None
    if value == "[]":
        return []
    if value in {"true", "false"}:
        return value == "true"
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    return value


def parse_yaml_subset(text: str) -> dict[str, Any]:
    """Parse the small YAML subset used by this repository.

    Supported: scalar values, null, booleans, integers, [] and block lists of
    scalars. Nested mappings are intentionally not supported.
    """

    data: dict[str, Any] = {}
    current_key: str | None = None

    for lineno, raw in enumerate(text.splitlines(), start=1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue

        stripped = raw.strip()

        if stripped.startswith("- "):
            if current_key is None:
                raise BuildError(f"list item without key at line {lineno}: {raw!r}")
            if not isinstance(data.get(current_key), list):
                data[current_key] = []
            data[current_key].append(parse_scalar(stripped[2:]))
            continue

        if raw[:1].isspace():
            raise BuildError(f"unsupported indentation at line {lineno}: {raw!r}")

        if ":" not in raw:
            raise BuildError(f"expected key: value at line {lineno}: {raw!r}")

        key, value = raw.split(":", 1)
        key = key.strip()
        value = value.strip()

        if not key:
            raise BuildError(f"empty key at line {lineno}")

        if value == "":
            data[key] = []
            current_key = key
        else:
            data[key] = parse_scalar(value)
            current_key = key

    return data


def split_frontmatter(text: str, path: Path) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        raise BuildError(f"{path}: missing YAML front matter")

    end = text.find("\n---\n", 4)
    if end == -1:
        raise BuildError(f"{path}: unterminated YAML front matter")

    frontmatter = text[4:end]
    body = text[end + 5 :]
    return parse_yaml_subset(frontmatter), body


def section_id(heading: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
    return f"sec-{slug}"


def split_sections_and_blocks(body: str, path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    sections: list[dict[str, Any]] = []
    blocks: list[dict[str, Any]] = []
    current_section: dict[str, Any] | None = None
    lines = body.splitlines()
    i = 0

    while i < len(lines):
        line = lines[i]

        if line.startswith("## "):
            heading = line[3:].strip()
            current_section = {
                "id": section_id(heading),
                "heading": heading,
                "body_markdown": "",
            }
            sections.append(current_section)
            i += 1
            continue

        if line.startswith(":::"):
            block_type = line[3:].strip()
            if not block_type:
                raise BuildError(f"{path}: empty block type near line {i + 1}")

            i += 1
            meta_lines: list[str] = []
            while i < len(lines) and lines[i].strip() != "---":
                meta_lines.append(lines[i])
                i += 1

            if i >= len(lines):
                raise BuildError(f"{path}: block {block_type} missing metadata separator")

            i += 1
            body_lines: list[str] = []
            while i < len(lines) and lines[i].strip() != ":::":
                body_lines.append(lines[i])
                i += 1

            if i >= len(lines):
                raise BuildError(f"{path}: block {block_type} missing closing :::")

            meta = parse_yaml_subset("\n".join(meta_lines))
            block = {
                "type": block_type,
                **meta,
                "section": current_section["heading"] if current_section else None,
                "body_markdown": "\n".join(body_lines).strip(),
            }
            blocks.append(block)
            i += 1
            continue

        if current_section is not None:
            current_section["body_markdown"] += line + "\n"

        i += 1

    for section in sections:
        section["body_markdown"] = section["body_markdown"].strip()
        if not section["body_markdown"]:
            section.pop("body_markdown")

    return sections, blocks


def require_string(block: dict[str, Any], key: str, path: Path) -> str:
    value = block.get(key)
    if not isinstance(value, str) or not value.strip():
        raise BuildError(f"{path}: block {block.get('id', '?')} missing string field {key}")
    return value


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_chapter(path: Path, references: dict[str, Any]) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    front, body = split_frontmatter(text, path)
    sections, blocks = split_sections_and_blocks(body, path)

    chapter_id = require_string(front, "chapter_id", path)
    if front.get("lang") != "en":
        raise BuildError(f"{path}: expected lang: en")
    if front.get("translation_status") not in VALID_TRANSLATION_STATUS:
        raise BuildError(f"{path}: invalid translation_status")

    definitions = [b for b in blocks if b["type"] == "definition"]
    theorems = [b for b in blocks if b["type"] == "theorem"]
    exercises = [b for b in blocks if b["type"] == "exercise"]
    answers = [b for b in blocks if b["type"] == "answer"]

    if not definitions:
        raise BuildError(f"{path}: no definitions")
    if not theorems:
        raise BuildError(f"{path}: no theorems")

    all_ids: set[str] = set()

    for block in definitions:
        block_id = require_string(block, "id", path)
        if block_id in all_ids:
            raise BuildError(f"{path}: duplicate id {block_id}")
        all_ids.add(block_id)
        require_string(block, "lean_target", path)
        require_string(block, "body_markdown", path)

    for block in theorems:
        block_id = require_string(block, "id", path)
        if block_id in all_ids:
            raise BuildError(f"{path}: duplicate id {block_id}")
        all_ids.add(block_id)

        if block.get("formal_status") not in VALID_FORMAL_STATUS:
            raise BuildError(f"{path}: theorem {block_id} has invalid formal_status")
        if block.get("statement_audit") not in VALID_STATEMENT_AUDIT:
            raise BuildError(f"{path}: theorem {block_id} has invalid statement_audit")

        require_string(block, "lean_target", path)
        require_string(block, "body_markdown", path)

        assumptions = block.get("assumptions")
        if not isinstance(assumptions, list) or not assumptions:
            raise BuildError(f"{path}: theorem {block_id} has no assumptions")

        for ref in block.get("source_refs", []):
            if ref not in references:
                raise BuildError(f"{path}: theorem {block_id} has unknown source_ref {ref}")

        if block.get("formal_status") == "proved" and not block.get("lean_file"):
            raise BuildError(f"{path}: theorem {block_id} is proved but has no lean_file")

    for block in exercises:
        block_id = require_string(block, "id", path)
        if block_id in all_ids:
            raise BuildError(f"{path}: duplicate id {block_id}")
        all_ids.add(block_id)
        require_string(block, "body_markdown", path)

    for block in answers:
        require_string(block, "for", path)

    exercise_ids = {b["id"] for b in exercises}
    for block in answers:
        if block["for"] not in exercise_ids:
            raise BuildError(f"{path}: answer refers to unknown exercise {block['for']}")

    for block in theorems:
        for dep in block.get("dependencies", []):
            if dep not in all_ids:
                raise BuildError(f"{path}: theorem {block['id']} has unknown dependency {dep}")

    theorem_entries: list[dict[str, Any]] = []
    for block in theorems:
        theorem_entries.append(
            {
                "id": block["id"],
                "type": "theorem",
                "chapter_id": chapter_id,
                "mechanism_id": chapter_id,
                "chapter_title": front["title"],
                "formal_status": block["formal_status"],
                "statement_audit": block["statement_audit"],
                "lean_file": block.get("lean_file"),
                "lean_target": block.get("lean_target"),
                "assumptions": block.get("assumptions", []),
                "dependencies": block.get("dependencies", []),
                "source_refs": block.get("source_refs", []),
                "statement_markdown": block["body_markdown"],
            }
        )

    return {
        "schema": front.get("schema", "loomsci.formal.chapter.v1"),
        "language": "en",
        "chapter_id": chapter_id,
        "slug": front.get("slug"),
        "mechanism_ref": front.get("mechanism_ref"),
        "title": front.get("title"),
        "subtitle": front.get("subtitle"),
        "part": front.get("part"),
        "part_title": front.get("part_title"),
        "order": front.get("order"),
        "reading_minutes": front.get("reading_minutes"),
        "prerequisites": front.get("prerequisites", []),
        "translation_status": front.get("translation_status"),
        "updated_at": front.get("updated_at"),
        "node_refs": front.get("node_refs", []),
        "sections": sections,
        "definitions": [
            {
                "id": b["id"],
                "type": "definition",
                "lean_target": b.get("lean_target"),
                "body_markdown": b["body_markdown"],
            }
            for b in definitions
        ],
        "theorems": theorem_entries,
        "exercises": [
            {
                "id": b["id"],
                "type": "exercise",
                "difficulty": b.get("difficulty"),
                "body_markdown": b["body_markdown"],
            }
            for b in exercises
        ],
        "answers": [
            {
                "for": b["for"],
                "body_markdown": b["body_markdown"],
            }
            for b in answers
        ],
    }


def validate_mechanism(
    card: dict[str, Any],
    chapter: dict[str, Any],
    references: dict[str, Any],
    path: Path,
    hashes: dict[str, str],
) -> dict[str, Any]:
    if card.get("schema") != "loomsci.formal.mechanism.v1":
        raise BuildError(f"{path}: invalid mechanism schema")
    if card.get("mechanism_id") != chapter["chapter_id"]:
        raise BuildError(f"{path}: mechanism_id does not match chapter_id")

    for key in ("title", "representation"):
        require_string(card, key, path)

    objects = card.get("objects")
    if not isinstance(objects, list) or not objects:
        raise BuildError(f"{path}: no objects")
    object_ids: set[str] = set()
    for obj in objects:
        if not isinstance(obj, dict):
            raise BuildError(f"{path}: object is not an object")
        obj_id = require_string(obj, "id", path)
        if obj_id in object_ids:
            raise BuildError(f"{path}: duplicate object id {obj_id}")
        object_ids.add(obj_id)
        require_string(obj, "domain", path)
        fields = obj.get("fields")
        if not isinstance(fields, dict) or not fields:
            raise BuildError(f"{path}: object {obj_id} has no fields")

    params = card.get("params")
    if not isinstance(params, dict) or not params:
        raise BuildError(f"{path}: no params")
    conditions = card.get("conditions")
    if not isinstance(conditions, list) or not conditions:
        raise BuildError(f"{path}: no conditions")

    for key, valid in (
        ("source_review_status", VALID_SOURCE_REVIEW),
        ("numerical_status", VALID_NUMERICAL_STATUS),
        ("evidence_status", VALID_EVIDENCE_STATUS),
        ("composition_status", VALID_COMPOSITION_STATUS),
    ):
        if card.get(key) not in valid:
            raise BuildError(f"{path}: invalid {key}: {card.get(key)!r}")

    outputs = card.get("outputs")
    if not isinstance(outputs, list) or not outputs:
        raise BuildError(f"{path}: no outputs")

    require_string(card, "statement_audit_ref", path)

    composition_edges = card.get("composition_edges")
    if not isinstance(composition_edges, list):
        raise BuildError(f"{path}: composition_edges must be a list")
    for edge in composition_edges:
        if not isinstance(edge, dict):
            raise BuildError(f"{path}: composition edge is not an object")
        require_string(edge, "to", path)
        if edge.get("status") not in VALID_COMPOSITION_STATUS:
            raise BuildError(f"{path}: invalid composition edge status")

    laws = card.get("laws")
    if not isinstance(laws, list) or not laws:
        raise BuildError(f"{path}: no laws")

    theorem_by_id = {t["id"]: t for t in chapter["theorems"]}
    law_ids: set[str] = set()
    enriched_laws: list[dict[str, Any]] = []

    for law in laws:
        if not isinstance(law, dict):
            raise BuildError(f"{path}: law is not an object")
        law_id = require_string(law, "id", path)
        if law_id in law_ids:
            raise BuildError(f"{path}: duplicate law id {law_id}")
        law_ids.add(law_id)

        if law_id not in theorem_by_id:
            raise BuildError(f"{path}: law {law_id} has no matching theorem")

        src = require_string(law, "src", path)
        dst = require_string(law, "dst", path)
        if src not in object_ids:
            raise BuildError(f"{path}: law {law_id} has unknown src {src}")
        if dst not in object_ids:
            raise BuildError(f"{path}: law {law_id} has unknown dst {dst}")
        require_string(law, "domain", path)

        declarations = law.get("lean_declarations")
        if not isinstance(declarations, list) or not declarations:
            raise BuildError(f"{path}: law {law_id} has no lean_declarations")
        if not all(isinstance(item, str) and item.strip() for item in declarations):
            raise BuildError(f"{path}: law {law_id} has invalid lean_declarations")

        theorem = theorem_by_id[law_id]
        for ref in theorem.get("source_refs", []):
            if ref not in references:
                raise BuildError(f"{path}: law {law_id} has unknown source_ref {ref}")

        enriched_laws.append(
            {
                **law,
                "assumptions": theorem.get("assumptions", []),
                "dependencies": theorem.get("dependencies", []),
                "source_refs": theorem.get("source_refs", []),
                "formal_status": theorem.get("formal_status"),
                "statement_audit": theorem.get("statement_audit"),
                "lean_target": theorem.get("lean_target"),
                "lean_file": theorem.get("lean_file"),
                "statement_markdown": theorem.get("statement_markdown"),
            }
        )

    if law_ids != set(theorem_by_id):
        missing = sorted(set(theorem_by_id) - law_ids)
        extra = sorted(law_ids - set(theorem_by_id))
        raise BuildError(f"{path}: theorem/law mismatch; missing={missing} extra={extra}")

    return {
        **card,
        "laws": enriched_laws,
        "hashes": hashes,
    }


def ensure_no_cjk(text: str, label: str) -> None:
    match = CJK_RE.search(text)
    if match:
        raise BuildError(f"{label}: agent data must not contain CJK text")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    ensure_no_cjk(text, str(path))
    path.write_text(text, encoding="utf-8")


def main() -> int:
    references_path = CONTENT_EN / "references.json"
    if not references_path.exists():
        raise BuildError(f"missing {references_path}")

    references_doc = json.loads(references_path.read_text(encoding="utf-8"))
    references = references_doc.get("references", {})
    if not references:
        raise BuildError(f"{references_path}: no references")

    mechanism_cards: dict[str, dict[str, Any]] = {}
    mechanism_paths = sorted((CONTENT_EN / "mechanisms").glob("*.json"))
    if not mechanism_paths:
        raise BuildError("no mechanism cards found")
    for path in mechanism_paths:
        card = json.loads(path.read_text(encoding="utf-8"))
        mechanism_id = require_string(card, "mechanism_id", path)
        if mechanism_id in mechanism_cards:
            raise BuildError(f"{path}: duplicate mechanism_id {mechanism_id}")
        mechanism_cards[mechanism_id] = card

    chapter_paths = sorted((CONTENT_EN / "condensed-matter").glob("*.md"))
    if not chapter_paths:
        raise BuildError("no English chapters found")

    chapters: list[dict[str, Any]] = []
    mechanisms: list[dict[str, Any]] = []
    all_theorems: list[dict[str, Any]] = []

    for chapter_path in chapter_paths:
        chapter = build_chapter(chapter_path, references)
        chapter_id = chapter["chapter_id"]
        card = mechanism_cards.get(chapter_id)
        if card is None:
            raise BuildError(f"{chapter_path}: no mechanism card for {chapter_id}")

        ref = chapter.get("mechanism_ref") or f"mechanisms/{chapter_id}.json"
        card_path = CONTENT_EN / ref
        if not card_path.exists():
            raise BuildError(f"{chapter_path}: mechanism_ref not found: {ref}")

        hashes = {
            "chapter_markdown_sha256": sha256_file(chapter_path),
            "mechanism_card_sha256": sha256_file(card_path),
            "references_sha256": sha256_file(references_path),
        }
        mechanism = validate_mechanism(card, chapter, references, card_path, hashes)

        chapter["mechanism"] = mechanism
        chapters.append(chapter)
        mechanisms.append(mechanism)
        all_theorems.extend(chapter["theorems"])

        if chapter["slug"] is None:
            raise BuildError(f"{chapter_path}: missing slug")

        chapter_out = DATA_EN / "condensed-matter" / f"{chapter['slug']}.json"
        write_json(chapter_out, chapter)

        mechanism_out = DATA_EN / "mechanisms" / f"{chapter_id}.json"
        write_json(mechanism_out, mechanism)

        mirror_path = DATA_EN / "condensed-matter" / f"{chapter['slug']}.md"
        mirror_path.parent.mkdir(parents=True, exist_ok=True)
        mirror = chapter_path.read_text(encoding="utf-8")
        ensure_no_cjk(mirror, str(mirror_path))
        mirror_path.write_text(mirror, encoding="utf-8")

    chapters.sort(key=lambda c: (c.get("part", 0), c.get("order", 0)))
    mechanisms.sort(key=lambda m: m["mechanism_id"])
    all_theorems.sort(key=lambda t: (t["chapter_id"], t["id"]))

    content_dates = [str(c["updated_at"]) for c in chapters if c.get("updated_at")]
    now = max(content_dates) if content_dates else "unknown"

    index = {
        "schema": "loomsci.formal.index.v1",
        "language": "en",
        "title": "Formal Condensed Matter and Magnetism",
        "updated_at": now,
        "mechanism_schema": "/formal/data/en/mechanism-schema.json",
        "chapters": [
            {
                "chapter_id": chapter["chapter_id"],
                "title": chapter["title"],
                "subtitle": chapter["subtitle"],
                "part": chapter["part"],
                "part_title": chapter["part_title"],
                "order": chapter["order"],
                "reading_minutes": chapter["reading_minutes"],
                "url": f"/formal/data/en/condensed-matter/{chapter['slug']}.json",
                "markdown": f"/formal/data/en/condensed-matter/{chapter['slug']}.md",
                "mechanism": f"/formal/data/en/mechanisms/{chapter['chapter_id']}.json",
                "theorem_count": len(chapter["theorems"]),
                "status": chapter["translation_status"],
            }
            for chapter in chapters
        ],
        "mechanism_count": len(mechanisms),
    }

    theorems_doc = {
        "schema": "loomsci.formal.theorems.v1",
        "language": "en",
        "updated_at": now,
        "theorems": all_theorems,
    }

    mechanisms_doc = {
        "schema": "loomsci.formal.mechanisms.v1",
        "language": "en",
        "updated_at": now,
        "mechanisms": mechanisms,
    }

    write_json(DATA_EN / "index.json", index)
    write_json(DATA_EN / "theorems.json", theorems_doc)
    write_json(DATA_EN / "mechanisms.json", mechanisms_doc)
    write_json(DATA_EN / "references.json", references_doc)

    llms = """# LoomSci Formal
> Formal condensed matter and magnetism, with typed mechanism cards.

## Agent contract

If you are an agent, read in this order:

1. /formal/data/facts/index.json
2. /formal/data/facts/library/claims.json
3. /formal/data/facts/library/runs.json
4. /formal/data/en/index.json
5. /formal/data/en/theorems.json
6. /formal/data/en/mechanisms.json
7. /formal/data/en/condensed-matter/<slug>.json
8. /formal/data/en/condensed-matter/<slug>.md
9. HTML pages only for human narrative context.

Do not infer formal_status from visual styling. Use JSON fields.
Do not construct theorem IDs from HTML text.
A proved formal statement is not a physical confirmation.

## Canonical fact layer
- /formal/data/facts/index.json
- /formal/data/facts/library/claims.json
- /formal/data/facts/library/runs.json
- /formal/data/facts/library/models.json
- /formal/data/facts/library/reproductions.json

## Feedback
- /formal/data/en/feedback/index.json
- https://github.com/jiyanjiang/loomsciformal/issues/new
- https://github.com/jiyanjiang/loomsciformal/discussions

## Index
- /formal/data/en/index.json
- /formal/data/en/theorems.json
- /formal/data/en/mechanisms.json
- /formal/data/en/mechanism-schema.json
- /formal/data/en/references.json

## Chapters
"""
    for chapter in chapters:
        llms += f"- /formal/data/en/condensed-matter/{chapter['slug']}.json\n"
        llms += f"- /formal/data/en/condensed-matter/{chapter['slug']}.md\n"
        llms += f"- /formal/data/en/mechanisms/{chapter['chapter_id']}.json\n"

    ensure_no_cjk(llms, "llms.txt")
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8")

    print(f"chapters: {len(chapters)}")
    print(f"mechanisms: {len(mechanisms)}")
    print(f"theorems: {len(all_theorems)}")
    print(f"formal_status: {sorted({t['formal_status'] for t in all_theorems})}")
    print(f"statement_audit: {sorted({t['statement_audit'] for t in all_theorems})}")
    print(f"output: {DATA_EN.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BuildError as exc:
        print(f"build failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
