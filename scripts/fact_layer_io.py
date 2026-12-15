"""Import the legacy JSON/Markdown seed into SQLite, export a fact view, and
compare the database against the legacy contract.

This module is intentionally conservative: it imports the current generated
JSON/Markdown seed, writes a separate deterministic export, and reports
entity-level parity. It does not modify the live site and does not cut the
renderer over to the database.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "en"
LIBRARY = ROOT / "library"
ZH = ROOT / "content" / "zh"
DEFAULT_DB = ROOT / "var" / "fact_layer.sqlite"

TARGET_SOURCES_BY_CLAIM = {
    "claim-heisenberg-chain-ground-energy": {"wojtkiewicz-skolasinski-2014"},
    "claim-co-domain-wall": {"moreno-2016-co-domain-wall"},
    "claim-inhomogeneous-ssh-zero-mode-scaling": {"parez-2026-inhomogeneous-ssh"},
    "claim-dice-magnon-chern-numbers": {"li-2026-dice-magnon"},
    "claim-pxp-floquet-chiral-imbalance": {"roy-2026-floquet"},
    "claim-spin1-kitaev-zero-mode-count": {"sharma-2026-spin1-kitaev"},
}


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def json_text(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


def connect(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(str(path))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 5000")
    return connection


def all_tables() -> list[str]:
    return [
        "change_log",
        "artifacts",
        "builds",
        "feedback_targets",
        "editorial_pages",
        "routes",
        "reproduction_values",
        "reproduction_runs",
        "reproduction_claims",
        "reproductions",
        "run_claims",
        "run_outputs",
        "numerical_runs",
        "numerical_claims",
        "numerical_models",
        "translations",
        "source_refs",
        "composition_edges",
        "mechanism_laws",
        "mechanism_objects",
        "mechanisms",
        "lean_declarations",
        "exercise_answers",
        "exercises",
        "theorems",
        "definitions",
        "chapter_sections",
        "chapters",
        "source_reviews",
        "sources",
        "knowledge_cards",
    ]


def clear_all(connection: sqlite3.Connection) -> None:
    for table in all_tables():
        connection.execute(f"DELETE FROM {table}")


def add_source_refs(
    connection: sqlite3.Connection,
    owner_type: str,
    owner_id: str,
    refs: Iterable[str] | None,
    role: str = "reference",
    target_ids: set[str] | None = None,
) -> None:
    for index, source_id in enumerate(refs or []):
        scope = "target" if target_ids and str(source_id) in target_ids else "background"
        connection.execute(
            "INSERT OR IGNORE INTO source_refs"
            "(owner_type, owner_id, source_id, role, review_scope, order_index)"
            " VALUES (?,?,?,?,?,?)",
            (owner_type, owner_id, str(source_id), role, scope, index),
        )


def put_translation(
    connection: sqlite3.Connection,
    entity_type: str,
    entity_id: str,
    field: str,
    text: Any,
) -> None:
    if text is None or text == "":
        return
    if isinstance(text, (dict, list)):
        text = json_text(text)
    connection.execute(
        "INSERT OR REPLACE INTO translations"
        "(entity_type, entity_id, field, lang, text) VALUES (?,?,?,?,?)",
        (entity_type, entity_id, field, "zh-CN", str(text)),
    )


def import_sources(connection: sqlite3.Connection) -> set[str]:
    source_ids: set[str] = set()
    references = load(DATA / "references.json")["references"]
    for source_id, item in references.items():
        extra = {
            key: value
            for key, value in item.items()
            if key not in {"authors", "title", "year"}
        }
        connection.execute(
            "INSERT OR REPLACE INTO sources"
            "(source_id, kind, title, authors_json, year, source_type, url,"
            " identifiers_json, license, abstract, review_status, notes)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                source_id,
                "reference",
                item.get("title", source_id),
                json_text(item.get("authors", [])),
                item.get("year"),
                "other",
                None,
                "{}",
                None,
                None,
                "pending",
                json_text(extra) if extra else None,
            ),
        )
        source_ids.add(source_id)

    cards = load(DATA / "library" / "sources.json")["sources"]
    for item in cards:
        source_id = item["source_id"]
        connection.execute(
            "INSERT OR REPLACE INTO sources"
            "(source_id, kind, title, authors_json, year, source_type, url,"
            " identifiers_json, license, abstract, review_status,"
            " technical_audit_json, notes, reviewer_type, reviewer_id,"
            " reviewer_runtime, reviewed_at, review_scope, review_report,"
            " review_report_sha256)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                source_id,
                "source_card",
                item.get("title", source_id),
                json_text(item.get("authors", [])),
                item.get("year"),
                item.get("source_type", "other"),
                item.get("url"),
                json_text(item.get("identifiers", {})),
                item.get("license"),
                item.get("abstract"),
                item.get("review_status", "pending"),
                json_text(item["technical_audit"]) if item.get("technical_audit") else None,
                item.get("notes"),
                item.get("reviewer_type"),
                item.get("reviewer_id"),
                item.get("reviewer_runtime"),
                item.get("reviewed_at"),
                item.get("review_scope"),
                item.get("review_report"),
                item.get("review_report_sha256"),
            ),
        )
        source_ids.add(source_id)
    return source_ids


def import_chapters(connection: sqlite3.Connection) -> set[str]:
    chapter_paths = sorted(
        (DATA / "condensed-matter").glob("*.json"),
        key=lambda path: load(path).get("order", 0),
    )
    theorem_display_order = {
        theorem["id"]: index
        for index, theorem in enumerate(load(DATA / "theorems.json")["theorems"])
    }
    all_theorems: set[str] = set()
    for path in chapter_paths:
        chapter = load(path)
        chapter_id = chapter["chapter_id"]
        connection.execute(
            "INSERT INTO chapters"
            "(chapter_id, slug, title, subtitle, part, part_title, order_index,"
            " reading_minutes, translation_status, prerequisites_json,"
            " node_refs_json, mechanism_ref, updated_at)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                chapter_id,
                chapter["slug"],
                chapter["title"],
                chapter.get("subtitle", ""),
                chapter.get("part", 1),
                chapter.get("part_title", ""),
                chapter.get("order", 0),
                chapter.get("reading_minutes"),
                chapter.get("translation_status", "source"),
                json_text(chapter.get("prerequisites", [])),
                json_text(chapter.get("node_refs", [])),
                chapter.get("mechanism_ref"),
                chapter.get("updated_at"),
            ),
        )
        for index, section in enumerate(chapter.get("sections", [])):
            connection.execute(
                "INSERT INTO chapter_sections"
                "(section_id, chapter_id, heading, body_markdown, order_index)"
                " VALUES (?,?,?,?,?)",
                (
                    section["id"],
                    chapter_id,
                    section.get("heading", ""),
                    section.get("body_markdown", ""),
                    index,
                ),
            )
        for index, definition in enumerate(chapter.get("definitions", [])):
            connection.execute(
                "INSERT INTO definitions"
                "(definition_id, chapter_id, body_markdown, lean_target, order_index)"
                " VALUES (?,?,?,?,?)",
                (
                    definition["id"],
                    chapter_id,
                    definition.get("body_markdown", ""),
                    definition.get("lean_target"),
                    index,
                ),
            )
            add_source_refs(
                connection, "definition", definition["id"],
                definition.get("source_refs", []),
            )
        for index, theorem in enumerate(chapter.get("theorems", [])):
            all_theorems.add(theorem["id"])
            connection.execute(
                "INSERT INTO theorems"
                "(theorem_id, chapter_id, statement_markdown, formal_status,"
                " statement_audit, lean_file, lean_target, assumptions_json,"
                " dependencies_json, order_index, display_order)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (
                    theorem["id"],
                    chapter_id,
                    theorem.get("statement_markdown", ""),
                    theorem.get("formal_status", "unstated"),
                    theorem.get("statement_audit", "pending"),
                    theorem.get("lean_file"),
                    theorem.get("lean_target"),
                    json_text(theorem.get("assumptions", [])),
                    json_text(theorem.get("dependencies", [])),
                    index,
                    theorem_display_order.get(theorem["id"], index),
                ),
            )
            add_source_refs(
                connection, "theorem", theorem["id"],
                theorem.get("source_refs", []),
            )
        answers = {item["for"]: item for item in chapter.get("answers", [])}
        for index, exercise in enumerate(chapter.get("exercises", [])):
            connection.execute(
                "INSERT INTO exercises"
                "(exercise_id, chapter_id, difficulty, body_markdown, order_index)"
                " VALUES (?,?,?,?,?)",
                (
                    exercise["id"],
                    chapter_id,
                    exercise.get("difficulty", "basic"),
                    exercise.get("body_markdown", ""),
                    index,
                ),
            )
            answer = answers.get(exercise["id"])
            if answer:
                connection.execute(
                    "INSERT INTO exercise_answers(exercise_id, body_markdown)"
                    " VALUES (?,?)",
                    (exercise["id"], answer.get("body_markdown", "")),
                )
    return all_theorems


def import_mechanisms(connection: sqlite3.Connection, theorem_ids: set[str]) -> None:
    paths = sorted((DATA / "mechanisms").glob("*.json"))
    for path in paths:
        mechanism = load(path)
        mechanism_id = mechanism["mechanism_id"]
        connection.execute(
            "INSERT INTO mechanisms"
            "(mechanism_id, title, representation, params_json,"
            " source_review_status, numerical_status, composition_status,"
            " evidence_status, conditions_json, hashes_json, outputs_json,"
            " statement_audit_ref)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                mechanism_id,
                mechanism.get("title", mechanism_id),
                mechanism.get("representation"),
                json_text(mechanism.get("params", {})),
                mechanism.get("source_review_status", "pending"),
                mechanism.get("numerical_status", "not_run"),
                mechanism.get("composition_status", "none"),
                mechanism.get("evidence_status", "open"),
                json_text(mechanism.get("conditions", [])),
                json_text(mechanism.get("hashes", {})),
                json_text(mechanism.get("outputs", [])),
                mechanism.get("statement_audit_ref"),
            ),
        )
        for index, obj in enumerate(mechanism.get("objects", [])):
            connection.execute(
                "INSERT INTO mechanism_objects"
                "(object_id, mechanism_id, domain, fields_json, order_index)"
                " VALUES (?,?,?,?,?)",
                (
                    obj["id"],
                    mechanism_id,
                    obj.get("domain", ""),
                    json_text(obj.get("fields", {})),
                    index,
                ),
            )
        for index, law in enumerate(mechanism.get("laws", [])):
            connection.execute(
                "INSERT INTO mechanism_laws"
                "(law_id, mechanism_id, statement_markdown, formal_status,"
                " statement_audit, lean_file, assumptions_json, order_index)"
                " VALUES (?,?,?,?,?,?,?,?)",
                (
                    law["id"],
                    mechanism_id,
                    law.get("statement_markdown", ""),
                    law.get("formal_status", "unstated"),
                    law.get("statement_audit", "pending"),
                    law.get("lean_file") or law.get("lean_target"),
                    json_text(law.get("assumptions", [])),
                    index,
                ),
            )
            add_source_refs(
                connection, "mechanism_law", law["id"],
                law.get("source_refs", []),
            )
            for declaration_index, declaration in enumerate(law.get("lean_declarations", [])):
                connection.execute(
                    "INSERT OR IGNORE INTO lean_declarations"
                    "(owner_type, owner_id, declaration, lean_file, order_index)"
                    " VALUES (?,?,?,?,?)",
                    (
                        "mechanism_law",
                        law["id"],
                        declaration,
                        law.get("lean_file") or law.get("lean_target") or "",
                        declaration_index,
                    ),
                )
                if law["id"] in theorem_ids:
                    connection.execute(
                        "INSERT OR IGNORE INTO lean_declarations"
                        "(owner_type, owner_id, declaration, lean_file, order_index)"
                        " VALUES (?,?,?,?,?)",
                        (
                            "theorem",
                            law["id"],
                            declaration,
                            law.get("lean_file") or law.get("lean_target") or "",
                            declaration_index,
                        ),
                    )
        for edge in mechanism.get("composition_edges", []):
            connection.execute(
                "INSERT OR REPLACE INTO composition_edges"
                "(from_mechanism_id, to_mechanism_id, status, note)"
                " VALUES (?,?,?,?)",
                (
                    mechanism_id,
                    edge["to"],
                    edge.get("status", "none"),
                    edge.get("note", ""),
                ),
            )
        add_source_refs(
            connection, "mechanism", mechanism_id,
            mechanism.get("source_refs", []),
        )


def import_numerical(connection: sqlite3.Connection) -> None:
    models = load(DATA / "library" / "models.json")["models"]
    claims = load(DATA / "library" / "claims.json")["claims"]
    runs = load(DATA / "library" / "runs.json")["runs"]
    reproductions = load(DATA / "library" / "reproductions.json")["reproductions"]
    library_updated_at = load(DATA / "library" / "index.json").get("updated_at", "")

    for model in models:
        connection.execute(
            "INSERT INTO numerical_models"
            "(model_id, title, system_type, degrees_of_freedom, boundary_conditions,"
            " regime, parameters_json, approximations_json, formal_refs_json, notes)"
            " VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                model["model_id"],
                model["title"],
                model.get("system_type", "other"),
                model.get("degrees_of_freedom", ""),
                model.get("boundary_conditions", ""),
                model.get("regime", ""),
                json_text(model.get("parameters", [])),
                json_text(model.get("approximations", [])),
                json_text(model.get("formal_refs", [])),
                model.get("notes"),
            ),
        )
        add_source_refs(
            connection, "numerical_model", model["model_id"],
            model.get("source_refs", []),
        )

    for claim in claims:
        connection.execute(
            "INSERT INTO numerical_claims"
            "(claim_id, model_id, title, page_slug, statement, observable, regime,"
            " formal_refs_json, limitations_json, result_columns_json,"
            " source_review_status, evidence_status, updated_at)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                claim["claim_id"],
                claim["model_id"],
                claim["title"],
                claim["page_slug"],
                claim.get("statement", ""),
                claim.get("observable", ""),
                claim.get("regime", ""),
                json_text(claim.get("formal_refs", {})),
                json_text(claim.get("limitations", [])),
                json_text(claim.get("result_columns", [])),
                claim.get("source_review_status", "pending"),
                claim.get("evidence_status", "open"),
                claim.get("updated_at") or library_updated_at,
            ),
        )
        add_source_refs(
            connection, "numerical_claim", claim["claim_id"],
            claim.get("source_refs", []),
            target_ids=TARGET_SOURCES_BY_CLAIM.get(claim["claim_id"], set()),
        )

    for run in runs:
        manifest_text = json_text(run)
        import hashlib

        connection.execute(
            "INSERT INTO numerical_runs"
            "(run_id, model_id, status, method_json, code_json, environment_json,"
            " parameters_json, units_json, seeds_json, convergence_json,"
            " validation_json, results_json, manifest_json, manifest_sha256,"
            " created_at)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                run["run_id"],
                run["model_id"],
                run["status"],
                json_text(run.get("method", {})),
                json_text(run.get("code", {})),
                json_text(run.get("environment", {})),
                json_text(run.get("parameters", {})),
                json_text(run.get("units", {})),
                json_text(run.get("seeds", [])),
                json_text(run.get("convergence", {})),
                json_text(run.get("validation", [])),
                json_text(run.get("results", [])),
                manifest_text,
                hashlib.sha256(manifest_text.encode("utf-8")).hexdigest(),
                run.get("created_at", ""),
            ),
        )
        for claim_id in run.get("claim_ids", []):
            connection.execute(
                "INSERT INTO run_claims(run_id, claim_id) VALUES (?,?)",
                (run["run_id"], claim_id),
            )
        for output_index, output in enumerate(run.get("outputs", [])):
            connection.execute(
                "INSERT INTO run_outputs(run_id, path, sha256, size_bytes, role, order_index)"
                " VALUES (?,?,?,?,?,?)",
                (
                    run["run_id"], output["path"], output["sha256"],
                    None, "output", output_index,
                ),
            )

    for reproduction in reproductions:
        comparison = reproduction.get("comparison", {})
        connection.execute(
            "INSERT INTO reproductions"
            "(reproduction_id, title, target, target_table, comparison_kind,"
            " comparison_metric, tolerance, comparison_notes, status,"
            " limitations_json, updated_at)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                reproduction["reproduction_id"],
                reproduction["title"],
                reproduction["target"],
                reproduction.get("target_table"),
                comparison.get("kind", "other"),
                comparison.get("metric", ""),
                float(comparison.get("tolerance", 0.0)),
                comparison.get("notes"),
                reproduction.get("status", "not_attempted"),
                json_text(reproduction.get("limitations", [])),
                reproduction.get("updated_at") or library_updated_at,
            ),
        )
        for claim_id in reproduction.get("claim_ids", []):
            connection.execute(
                "INSERT INTO reproduction_claims(reproduction_id, claim_id)"
                " VALUES (?,?)",
                (reproduction["reproduction_id"], claim_id),
            )
        for run_id in reproduction.get("run_refs", []):
            connection.execute(
                "INSERT INTO reproduction_runs(reproduction_id, run_id)"
                " VALUES (?,?)",
                (reproduction["reproduction_id"], run_id),
            )
        target_ids: set[str] = set()
        for claim_id in reproduction.get("claim_ids", []):
            target_ids.update(TARGET_SOURCES_BY_CLAIM.get(claim_id, set()))
        add_source_refs(
            connection, "reproduction", reproduction["reproduction_id"],
            reproduction.get("source_refs", []),
            target_ids=target_ids,
        )
        for index, value in enumerate(reproduction.get("reference_values", [])):
            label = value.get("label") or f"value-{index}"
            connection.execute(
                "INSERT OR REPLACE INTO reproduction_values"
                "(reproduction_id, label, value_json, order_index) VALUES (?,?,?,?)",
                (
                    reproduction["reproduction_id"],
                    str(label),
                    json_text(value),
                    index,
                ),
            )


def import_source_reviews(connection: sqlite3.Connection) -> set[str]:
    reviewed_sources: set[str] = set()
    review_dir = LIBRARY / "source_reviews"
    if review_dir.exists():
        for path in sorted(review_dir.glob("*.json")):
            review = load(path)
            connection.execute(
                "INSERT OR REPLACE INTO source_reviews"
                "(review_id, source_id, reviewer_type, reviewer_id,"
                " reviewer_runtime, review_scope, decision, target,"
                " checklist_json, notes, evidence_ref, report_path,"
                " report_sha256, created_at)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    review["review_id"],
                    review["source_id"],
                    review["reviewer_type"],
                    review["reviewer_id"],
                    review.get("reviewer_runtime"),
                    review["review_scope"],
                    review["decision"],
                    review.get("target", ""),
                    json_text(review.get("checklist", {})),
                    review.get("notes", ""),
                    review.get("evidence_ref"),
                    review.get("report_path"),
                    review.get("report_sha256"),
                    review.get("created_at", ""),
                ),
            )
            reviewed_sources.add(review["source_id"])

    for source_id in sorted(reviewed_sources):
        latest = connection.execute(
            "SELECT * FROM source_reviews WHERE source_id=? "
            "ORDER BY created_at DESC, review_id DESC LIMIT 1",
            (source_id,),
        ).fetchone()
        if not latest:
            continue
        review_status = {
            "passed": "reviewed",
            "flagged": "flagged",
            "pending": "pending",
        }[latest["decision"]]
        connection.execute(
            "UPDATE sources SET review_status=?, reviewer_type=?, reviewer_id=?,"
            " reviewer_runtime=?, reviewed_at=?, review_scope=? WHERE source_id=?",
            (
                review_status,
                latest["reviewer_type"],
                latest["reviewer_id"],
                latest["reviewer_runtime"],
                latest["created_at"],
                latest["review_scope"],
                source_id,
            ),
        )

    for claim in connection.execute(
        "SELECT claim_id FROM numerical_claims ORDER BY claim_id"
    ):
        target_ids = [
            row["source_id"]
            for row in connection.execute(
                "SELECT source_id FROM source_refs WHERE owner_type='numerical_claim'"
                " AND owner_id=? AND review_scope='target' ORDER BY order_index",
                (claim["claim_id"],),
            )
        ]
        if not target_ids:
            continue
        decisions = []
        for source_id in target_ids:
            latest = connection.execute(
                "SELECT decision FROM source_reviews WHERE source_id=? "
                "ORDER BY created_at DESC, review_id DESC LIMIT 1",
                (source_id,),
            ).fetchone()
            decisions.append(latest["decision"] if latest else "pending")
        if any(decision == "flagged" for decision in decisions):
            claim_status = "flagged"
        elif decisions and all(decision == "passed" for decision in decisions):
            claim_status = "reviewed"
        else:
            claim_status = "pending"
        connection.execute(
            "UPDATE numerical_claims SET source_review_status=? WHERE claim_id=?",
            (claim_status, claim["claim_id"]),
        )
    return reviewed_sources


def import_feedback(connection: sqlite3.Connection) -> None:
    path = DATA / "feedback" / "index.json"
    if not path.exists():
        return
    feedback = load(path)
    for page in feedback.get("pages", {}).values():
        connection.execute(
            "INSERT OR REPLACE INTO feedback_targets"
            "(feedback_id, owner_type, owner_id, page_route, issue_url, discussion_url)"
            " VALUES (?,?,?,?,?,?)",
            (
                page["feedback_id"],
                page.get("type", "other"),
                page.get("claim_id") or page["feedback_id"],
                page.get("urls", {}).get("zh"),
                feedback.get("issue_url", ""),
                feedback.get("discussions_url", ""),
            ),
        )


def import_translations(connection: sqlite3.Connection) -> None:
    for path in sorted((ZH / "condensed-matter").glob("*.zh.json")):
        overlay = load(path)
        chapter_id = overlay.get("chapter_id")
        for field in ("title", "subtitle", "lead", "part_title"):
            put_translation(connection, "chapter", chapter_id, field, overlay.get(field))
        for section_id, text in overlay.get("section_titles", {}).items():
            put_translation(
                connection, "chapter_section",
                f"{chapter_id}::{section_id}", "heading", text,
            )
        for section_id, text in overlay.get("sections", {}).items():
            put_translation(
                connection, "chapter_section",
                f"{chapter_id}::{section_id}", "body_markdown", text,
            )
        for definition_id, text in overlay.get("definitions", {}).items():
            put_translation(connection, "definition", definition_id, "body_markdown", text)
        for theorem_id, text in overlay.get("theorems", {}).items():
            put_translation(connection, "theorem", theorem_id, "statement_markdown", text)
        for theorem_id, assumptions in overlay.get("theorem_assumptions", {}).items():
            put_translation(connection, "theorem", theorem_id, "assumptions_json", assumptions)
        for exercise_id, text in overlay.get("exercises", {}).items():
            put_translation(connection, "exercise", exercise_id, "body_markdown", text)
        for exercise_id, text in overlay.get("answers", {}).items():
            put_translation(connection, "answer", exercise_id, "body_markdown", text)
        mechanism_id = chapter_id
        put_translation(
            connection, "mechanism", mechanism_id, "title",
            overlay.get("mechanism_title"),
        )
        put_translation(
            connection, "mechanism", mechanism_id, "conditions_json",
            overlay.get("mechanism_conditions"),
        )
        for object_id, text in overlay.get("mechanism_object_domains", {}).items():
            put_translation(
                connection, "mechanism_object",
                f"{mechanism_id}::{object_id}", "domain", text,
            )

    for path in sorted((ZH / "numerics").glob("*.zh.json")):
        overlay = load(path)
        claim_id = overlay.get("claim_id")
        if not claim_id:
            continue
        for field in ("title", "statement", "observable", "reproduction_title", "reproduction_target"):
            put_translation(connection, "numerical_claim", claim_id, field, overlay.get(field))
        for source_field, target_field in (
            ("limitations", "limitations_json"),
            ("reproduction_limitations", "reproduction_limitations_json"),
            ("labels", "labels_json"),
        ):
            if source_field in overlay:
                put_translation(
                    connection, "numerical_claim", claim_id,
                    target_field, overlay[source_field],
                )


def import_knowledge_cards(connection: sqlite3.Connection) -> None:
    """Import standard knowledge cards and their Chinese presentation overlays."""
    cards_dir = LIBRARY / "knowledge_cards"
    if not cards_dir.exists():
        return
    zh_dir = ZH / "knowledge_cards"
    for path in sorted(cards_dir.glob("*.json")):
        card = load(path)
        card_id = card["card_id"]
        connection.execute(
            "INSERT OR REPLACE INTO knowledge_cards"
            "(card_id, title, kind, domain, summary_markdown, notation_refs_json,"
            " textbook_anchor, entered_at, status) VALUES (?,?,?,?,?,?,?,?,?)",
            (
                card_id,
                card["title"],
                card["kind"],
                card["domain"],
                card["summary_markdown"],
                json_text(card.get("notation_refs", [])),
                card.get("textbook_anchor"),
                card["entered_at"],
                card.get("status", "active"),
            ),
        )
        add_source_refs(
            connection, "knowledge_card", card_id, card.get("source_refs", [])
        )
        zh_path = zh_dir / f"{card_id}.zh.json"
        if zh_path.exists():
            overlay = load(zh_path)
            for field in ("title", "summary_markdown"):
                put_translation(
                    connection, "knowledge_card", card_id, field, overlay.get(field)
                )


def load_front_matter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            _, front_matter, body = parts
            for line in front_matter.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip().strip('"')
    return meta, body


def import_routes(connection: sqlite3.Connection) -> None:
    def add_route(
        route: str,
        page_type: str,
        owner_type: str | None = None,
        owner_id: str | None = None,
        order: int = 0,
    ) -> None:
        connection.execute(
            "INSERT OR REPLACE INTO routes"
            "(route, lang, page_type, owner_type, owner_id, enabled, indexable, sort_order)"
            " VALUES (?,?,?,?,?,?,?,?)",
            (route, "zh-CN", page_type, owner_type, owner_id, 1, 0, order),
        )

    add_route("/formal/zh/", "other")
    add_route("/formal/zh/condensed-matter/", "other")
    add_route("/formal/zh/mechanisms/", "other")
    add_route("/formal/zh/numerics/", "numerics_index")
    add_route("/formal/zh/status/", "status")
    add_route("/formal/zh/reference/", "reference")
    add_route("/formal/zh/digest/", "other")
    card_count = connection.execute("SELECT COUNT(*) FROM knowledge_cards").fetchone()[0]
    card_pages = max(1, (int(card_count) + 29) // 30)
    for page_number in range(1, card_pages + 1):
        route = (
            "/formal/zh/knowledge-cards/"
            if page_number == 1
            else f"/formal/zh/knowledge-cards/page-{page_number}/"
        )
        add_route(route, "other")
    for chapter in connection.execute(
        "SELECT chapter_id, slug, order_index FROM chapters ORDER BY order_index"
    ):
        add_route(
            f"/formal/zh/condensed-matter/{chapter['slug']}/",
            "chapter",
            "chapter",
            chapter["chapter_id"],
            chapter["order_index"],
        )
    for mechanism in connection.execute(
        "SELECT mechanism_id FROM mechanisms ORDER BY mechanism_id"
    ):
        add_route(
            f"/formal/zh/mechanisms/{mechanism['mechanism_id']}/",
            "mechanism",
            "mechanism",
            mechanism["mechanism_id"],
        )
    for claim in connection.execute(
        "SELECT claim_id, page_slug FROM numerical_claims ORDER BY page_slug"
    ):
        add_route(
            f"/formal/zh/numerics/{claim['page_slug']}/",
            "numerical_claim",
            "numerical_claim",
            claim["claim_id"],
        )
    for part_dir in sorted(ZH.glob("part-*")):
        if not part_dir.is_dir():
            continue
        part_name = part_dir.name
        base_route = f"/formal/zh/{part_name}/"
        for path in sorted(part_dir.glob("*.md")):
            slug = path.stem
            if slug == "overview":
                route = base_route
                page_type = "part"
            elif slug.startswith("problem-set-"):
                route = f"{base_route}{slug}/"
                page_type = "problem_set"
            elif slug.startswith("lab-"):
                route = f"{base_route}{slug}/"
                page_type = "lab"
            else:
                continue
            meta, body = load_front_matter(path)
            add_route(route, page_type)
            connection.execute(
                "INSERT OR REPLACE INTO editorial_pages"
                "(page_id, route, title, lead, body_markdown, page_type, meta_json)"
                " VALUES (?,?,?,?,?,?,?)",
                (
                    f"zh-{part_name}-{slug}",
                    route,
                    meta.get("title", slug),
                    meta.get("lead", ""),
                    body,
                    page_type,
                    json_text({"kicker": meta.get("kicker", "")}),
                ),
            )


def import_legacy(db_path: Path, replace: bool = False) -> dict[str, int]:
    connection = connect(db_path)
    try:
        connection.execute("BEGIN IMMEDIATE")
        if replace:
            clear_all(connection)
        else:
            existing = connection.execute("SELECT COUNT(*) FROM chapters").fetchone()[0]
            if existing:
                raise SystemExit("database already contains chapters; use --replace")
        import_sources(connection)
        theorem_ids = import_chapters(connection)
        import_mechanisms(connection, theorem_ids)
        import_numerical(connection)
        import_source_reviews(connection)
        import_feedback(connection)
        import_translations(connection)
        import_knowledge_cards(connection)
        import_routes(connection)
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
    return export_counts(db_path)


def export_counts(db_path: Path) -> dict[str, int]:
    connection = connect(db_path)
    try:
        tables = [
            "sources", "chapters", "chapter_sections", "definitions", "theorems",
            "exercises", "exercise_answers", "lean_declarations", "mechanisms",
            "mechanism_objects", "mechanism_laws", "composition_edges",
            "source_refs", "translations", "numerical_models",
            "numerical_claims", "numerical_runs", "run_outputs", "run_claims",
            "reproductions", "reproduction_claims", "reproduction_runs",
            "reproduction_values", "routes", "editorial_pages",
            "feedback_targets",
            "source_reviews", "knowledge_cards",
        ]
        return {
            table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            for table in tables
        }
    finally:
        connection.close()


def decode_row(row: sqlite3.Row) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key in row.keys():
        value = row[key]
        if key.endswith("_json"):
            try:
                result[key[:-5]] = json.loads(value) if value else None
            except json.JSONDecodeError:
                result[key[:-5]] = value
        else:
            result[key] = value
    return result


def rows(connection: sqlite3.Connection, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    return [decode_row(row) for row in connection.execute(sql, params).fetchall()]


def export_db(db_path: Path, out: Path) -> dict[str, Any]:
    connection = connect(db_path)
    out.mkdir(parents=True, exist_ok=True)
    try:
        counts = export_counts(db_path)
        schema_version = connection.execute(
            "SELECT version FROM schema_migrations ORDER BY version DESC LIMIT 1"
        ).fetchone()[0]
        manifest = {
            "schema": "loomsci.fact_db.export.v1",
            "schema_version": schema_version,
            "counts": counts,
            "files": [],
        }
        files: dict[str, Any] = {
            "sources.json": rows(connection, "SELECT * FROM sources ORDER BY source_id"),
            "chapters.json": rows(connection, "SELECT * FROM chapters ORDER BY part, order_index"),
            "sections.json": rows(connection, "SELECT * FROM chapter_sections ORDER BY chapter_id, order_index"),
            "definitions.json": rows(connection, "SELECT * FROM definitions ORDER BY chapter_id, order_index"),
            "theorems.json": rows(connection, "SELECT * FROM theorems ORDER BY chapter_id, order_index"),
            "exercises.json": rows(connection, "SELECT * FROM exercises ORDER BY chapter_id, order_index"),
            "exercise_answers.json": rows(connection, "SELECT * FROM exercise_answers ORDER BY exercise_id"),
            "mechanisms.json": rows(connection, "SELECT * FROM mechanisms ORDER BY mechanism_id"),
            "mechanism_objects.json": rows(connection, "SELECT * FROM mechanism_objects ORDER BY mechanism_id, order_index"),
            "mechanism_laws.json": rows(connection, "SELECT * FROM mechanism_laws ORDER BY mechanism_id, order_index"),
            "composition_edges.json": rows(connection, "SELECT * FROM composition_edges ORDER BY from_mechanism_id, to_mechanism_id"),
            "lean_declarations.json": rows(connection, "SELECT * FROM lean_declarations ORDER BY owner_type, owner_id, order_index"),
            "translations.json": rows(connection, "SELECT * FROM translations ORDER BY entity_type, entity_id, field, lang"),
            "source_refs.json": rows(connection, "SELECT * FROM source_refs ORDER BY owner_type, owner_id, order_index"),
            "numerical_models.json": rows(connection, "SELECT * FROM numerical_models ORDER BY model_id"),
            "numerical_claims.json": rows(connection, "SELECT * FROM numerical_claims ORDER BY claim_id"),
            "numerical_runs.json": rows(connection, "SELECT * FROM numerical_runs ORDER BY run_id"),
            "run_outputs.json": rows(connection, "SELECT * FROM run_outputs ORDER BY run_id, path"),
            "run_claims.json": rows(connection, "SELECT * FROM run_claims ORDER BY run_id, claim_id"),
            "reproductions.json": rows(connection, "SELECT * FROM reproductions ORDER BY reproduction_id"),
            "reproduction_claims.json": rows(connection, "SELECT * FROM reproduction_claims ORDER BY reproduction_id, claim_id"),
            "reproduction_runs.json": rows(connection, "SELECT * FROM reproduction_runs ORDER BY reproduction_id, run_id"),
            "reproduction_values.json": rows(connection, "SELECT * FROM reproduction_values ORDER BY reproduction_id, order_index"),
            "routes.json": rows(connection, "SELECT * FROM routes ORDER BY route"),
            "editorial_pages.json": rows(connection, "SELECT * FROM editorial_pages ORDER BY page_id"),
            "feedback_targets.json": rows(connection, "SELECT * FROM feedback_targets ORDER BY feedback_id"),
            "source_reviews.json": rows(connection, "SELECT * FROM source_reviews ORDER BY source_id, created_at"),
            "knowledge_cards.json": rows(connection, "SELECT * FROM knowledge_cards ORDER BY entered_at DESC, card_id"),
        }
        for name, payload in files.items():
            path = out / name
            path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            manifest["files"].append({"path": name, "count": len(payload)})
        (out / "index.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        (out / "README.txt").write_text(
            "LoomSci fact database export.\n"
            "Generated from SQLite. Do not edit these files by hand.\n"
            "The live site is not cut over to this export yet.\n",
            encoding="utf-8",
        )
        return manifest
    finally:
        connection.close()


def ids_from(records: Iterable[dict[str, Any]], key: str) -> set[str]:
    return {str(record[key]) for record in records if record.get(key) is not None}


def parity_report(db_path: Path, out: Path) -> dict[str, Any]:
    connection = connect(db_path)
    report: dict[str, Any] = {"schema": "loomsci.fact_db.parity.v1", "checks": []}
    try:
        db_chapters = rows(connection, "SELECT chapter_id FROM chapters")
        db_theorems = rows(connection, "SELECT theorem_id, formal_status, statement_audit FROM theorems")
        db_mechanisms = rows(connection, "SELECT mechanism_id FROM mechanisms")
        db_sources = rows(connection, "SELECT source_id FROM sources")
        db_models = rows(connection, "SELECT model_id FROM numerical_models")
        db_claims = rows(connection, "SELECT claim_id, source_review_status, evidence_status FROM numerical_claims")
        db_runs = rows(connection, "SELECT run_id, status FROM numerical_runs")
        db_outputs = rows(connection, "SELECT run_id, path, sha256 FROM run_outputs")
        db_repros = rows(connection, "SELECT reproduction_id, status FROM reproductions")
        db_exercises = rows(connection, "SELECT exercise_id FROM exercises")

        legacy_chapters = [load(path) for path in sorted((DATA / "condensed-matter").glob("*.json"))]
        legacy_theorems = load(DATA / "theorems.json")["theorems"]
        legacy_mechanisms = load(DATA / "mechanisms.json")["mechanisms"]
        legacy_references = load(DATA / "references.json")["references"]
        legacy_sources = load(DATA / "library" / "sources.json")["sources"]
        legacy_models = load(DATA / "library" / "models.json")["models"]
        legacy_claims = load(DATA / "library" / "claims.json")["claims"]
        legacy_runs = load(DATA / "library" / "runs.json")["runs"]
        legacy_repros = load(DATA / "library" / "reproductions.json")["reproductions"]
        legacy_exercises = [exercise for chapter in legacy_chapters for exercise in chapter.get("exercises", [])]
        legacy_source_ids = set(legacy_references) | {item["source_id"] for item in legacy_sources}

        def check(name: str, actual: Any, expected: Any, ok: bool | None = None) -> None:
            passed = actual == expected if ok is None else bool(ok)
            report["checks"].append(
                {"name": name, "passed": passed, "actual": actual, "expected": expected}
            )

        check("chapter_count", len(db_chapters), len(legacy_chapters))
        check("theorem_count", len(db_theorems), len(legacy_theorems))
        check("mechanism_count", len(db_mechanisms), len(legacy_mechanisms))
        check("source_count", len(db_sources), len(legacy_source_ids))
        check("model_count", len(db_models), len(legacy_models))
        check("claim_count", len(db_claims), len(legacy_claims))
        check("run_count", len(db_runs), len(legacy_runs))
        check("reproduction_count", len(db_repros), len(legacy_repros))
        check("exercise_count", len(db_exercises), len(legacy_exercises))
        check(
            "chapter_ids",
            sorted(ids_from(db_chapters, "chapter_id")),
            sorted(ids_from(legacy_chapters, "chapter_id")),
        )
        check(
            "theorem_ids",
            sorted(ids_from(db_theorems, "theorem_id")),
            sorted(ids_from(legacy_theorems, "id")),
        )
        check(
            "mechanism_ids",
            sorted(ids_from(db_mechanisms, "mechanism_id")),
            sorted(ids_from(legacy_mechanisms, "mechanism_id")),
        )
        check(
            "source_ids",
            sorted(ids_from(db_sources, "source_id")),
            sorted(legacy_source_ids),
        )
        check(
            "run_ids",
            sorted(ids_from(db_runs, "run_id")),
            sorted(ids_from(legacy_runs, "run_id")),
        )
        check(
            "theorem_statuses",
            sorted((row["theorem_id"], row["formal_status"], row["statement_audit"]) for row in db_theorems),
            sorted((row["id"], row["formal_status"], row["statement_audit"]) for row in legacy_theorems),
        )
        db_output_set = sorted((row["run_id"], row["path"], row["sha256"]) for row in db_outputs)
        legacy_output_set = sorted(
            (run["run_id"], output["path"], output["sha256"])
            for run in legacy_runs
            for output in run.get("outputs", [])
        )
        check("run_output_hashes", db_output_set, legacy_output_set)
        check(
            "claim_source_evidence",
            sorted((row["claim_id"], row["source_review_status"], row["evidence_status"]) for row in db_claims),
            sorted((row["claim_id"], row["source_review_status"], row["evidence_status"]) for row in legacy_claims),
        )
        check(
            "reproduction_statuses",
            sorted((row["reproduction_id"], row["status"]) for row in db_repros),
            sorted((row["reproduction_id"], row["status"]) for row in legacy_repros),
        )
        report["passed"] = all(item["passed"] for item in report["checks"])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return report
    finally:
        connection.close()
