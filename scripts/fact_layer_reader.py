"""Read the SQLite fact layer into the structures used by build_public.py.

This is the Phase D adapter: the page renderer should not read the legacy
generated JSON directly. It receives the same in-memory shape from SQLite.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fact_layer_io import connect, rows


def _json(value: Any, default: Any) -> Any:
    if value is None or value == "":
        return default
    if isinstance(value, (dict, list)):
        return value
    return json.loads(value)


def _source_refs(connection, owner_type: str, owner_id: str) -> list[str]:
    result = connection.execute(
        "SELECT source_id FROM source_refs WHERE owner_type=? AND owner_id=? "
        "ORDER BY order_index, source_id",
        (owner_type, owner_id),
    ).fetchall()
    return [row["source_id"] for row in result]


def _lean(connection, owner_type: str, owner_id: str) -> list[str]:
    result = connection.execute(
        "SELECT declaration FROM lean_declarations WHERE owner_type=? AND owner_id=? "
        "ORDER BY order_index, declaration",
        (owner_type, owner_id),
    ).fetchall()
    return [row["declaration"] for row in result]


def load_data(db_path: Path) -> dict[str, Any]:
    connection = connect(db_path)
    try:
        chapter_rows = rows(connection, "SELECT * FROM chapters ORDER BY part, order_index")
        section_rows = rows(connection, "SELECT * FROM chapter_sections ORDER BY chapter_id, order_index")
        definition_rows = rows(connection, "SELECT * FROM definitions ORDER BY chapter_id, order_index")
        theorem_rows = rows(connection, "SELECT * FROM theorems ORDER BY chapter_id, order_index")
        exercise_rows = rows(connection, "SELECT * FROM exercises ORDER BY chapter_id, order_index")
        answer_rows = rows(connection, "SELECT * FROM exercise_answers")
        mechanism_rows = rows(connection, "SELECT * FROM mechanisms ORDER BY mechanism_id")
        object_rows = rows(connection, "SELECT * FROM mechanism_objects ORDER BY mechanism_id, order_index")
        law_rows = rows(connection, "SELECT * FROM mechanism_laws ORDER BY mechanism_id, order_index")
        edge_rows = rows(connection, "SELECT * FROM composition_edges ORDER BY from_mechanism_id, to_mechanism_id")

        law_to_mechanism = {row["law_id"]: row["mechanism_id"] for row in law_rows}
        chapter_titles = {row["chapter_id"]: row["title"] for row in chapter_rows}
        sections_by: dict[str, list[dict[str, Any]]] = {}
        for row in section_rows:
            sections_by.setdefault(row["chapter_id"], []).append(
                {
                    "id": row["section_id"],
                    "heading": row["heading"],
                    "body_markdown": row["body_markdown"],
                }
            )
        definitions_by: dict[str, list[dict[str, Any]]] = {}
        for row in definition_rows:
            definitions_by.setdefault(row["chapter_id"], []).append(
                {
                    "id": row["definition_id"],
                    "type": "definition",
                    "body_markdown": row["body_markdown"],
                    "lean_target": row["lean_target"],
                    "source_refs": _source_refs(connection, "definition", row["definition_id"]),
                }
            )
        theorems_by: dict[str, list[dict[str, Any]]] = {}
        theorems_flat: list[dict[str, Any]] = []
        for row in theorem_rows:
            theorem = {
                "id": row["theorem_id"],
                "type": "theorem",
                "chapter_id": row["chapter_id"],
                "mechanism_id": law_to_mechanism.get(row["theorem_id"]),
                "chapter_title": chapter_titles.get(row["chapter_id"], ""),
                "formal_status": row["formal_status"],
                "statement_audit": row["statement_audit"],
                "lean_file": row["lean_file"],
                "lean_target": row["lean_target"],
                "assumptions": row["assumptions"],
                "dependencies": row["dependencies"],
                "source_refs": _source_refs(connection, "theorem", row["theorem_id"]),
                "statement_markdown": row["statement_markdown"],
                "display_order": row["display_order"],
            }
            theorems_by.setdefault(row["chapter_id"], []).append(theorem)
            theorems_flat.append(theorem)
        exercises_by: dict[str, list[dict[str, Any]]] = {}
        for row in exercise_rows:
            exercises_by.setdefault(row["chapter_id"], []).append(
                {
                    "id": row["exercise_id"],
                    "type": "exercise",
                    "difficulty": row["difficulty"],
                    "body_markdown": row["body_markdown"],
                }
            )
        answers_by: dict[str, list[dict[str, Any]]] = {}
        for row in answer_rows:
            exercise = connection.execute(
                "SELECT chapter_id FROM exercises WHERE exercise_id=?",
                (row["exercise_id"],),
            ).fetchone()
            if exercise:
                answers_by.setdefault(exercise["chapter_id"], []).append(
                    {"for": row["exercise_id"], "body_markdown": row["body_markdown"]}
                )

        chapters: dict[str, dict[str, Any]] = {}
        for row in chapter_rows:
            chapter_id = row["chapter_id"]
            chapters[chapter_id] = {
                "schema": "loomsci.formal.chapter.v1",
                "chapter_id": chapter_id,
                "slug": row["slug"],
                "title": row["title"],
                "subtitle": row["subtitle"],
                "part": row["part"],
                "part_title": row["part_title"],
                "order": row["order_index"],
                "reading_minutes": row["reading_minutes"],
                "prerequisites": row["prerequisites"],
                "node_refs": row["node_refs"],
                "translation_status": row["translation_status"],
                "mechanism_ref": row["mechanism_ref"],
                "updated_at": row["updated_at"],
                "sections": sections_by.get(chapter_id, []),
                "definitions": definitions_by.get(chapter_id, []),
                "theorems": theorems_by.get(chapter_id, []),
                "exercises": exercises_by.get(chapter_id, []),
                "answers": answers_by.get(chapter_id, []),
            }

        objects_by: dict[str, list[dict[str, Any]]] = {}
        for row in object_rows:
            objects_by.setdefault(row["mechanism_id"], []).append(
                {
                    "id": row["object_id"],
                    "domain": row["domain"],
                    "fields": row["fields"],
                }
            )
        laws_by: dict[str, list[dict[str, Any]]] = {}
        for row in law_rows:
            laws_by.setdefault(row["mechanism_id"], []).append(
                {
                    "id": row["law_id"],
                    "src": row["law_id"],
                    "dst": row["law_id"],
                    "statement_markdown": row["statement_markdown"],
                    "formal_status": row["formal_status"],
                    "statement_audit": row["statement_audit"],
                    "lean_file": row["lean_file"],
                    "lean_target": row["lean_file"],
                    "assumptions": row["assumptions"],
                    "dependencies": [],
                    "source_refs": _source_refs(connection, "mechanism_law", row["law_id"]),
                    "lean_declarations": _lean(connection, "mechanism_law", row["law_id"]),
                }
            )
        edges_by: dict[str, list[dict[str, Any]]] = {}
        for row in edge_rows:
            edges_by.setdefault(row["from_mechanism_id"], []).append(
                {
                    "to": row["to_mechanism_id"],
                    "status": row["status"],
                    "note": row["note"],
                }
            )

        mechanisms: list[dict[str, Any]] = []
        for row in mechanism_rows:
            mechanism_id = row["mechanism_id"]
            mechanisms.append(
                {
                    "schema": "loomsci.formal.mechanism.v1",
                    "mechanism_id": mechanism_id,
                    "title": row["title"],
                    "representation": row["representation"],
                    "params": row["params"],
                    "source_review_status": row["source_review_status"],
                    "numerical_status": row["numerical_status"],
                    "composition_status": row["composition_status"],
                    "evidence_status": row["evidence_status"],
                    "conditions": row["conditions"],
                    "hashes": row["hashes"],
                    "outputs": row["outputs"],
                    "statement_audit_ref": row["statement_audit_ref"],
                    "objects": objects_by.get(mechanism_id, []),
                    "laws": laws_by.get(mechanism_id, []),
                    "composition_edges": edges_by.get(mechanism_id, []),
                }
            )

        updated_at = max(
            (str(row["updated_at"]) for row in chapter_rows if row["updated_at"]),
            default="",
        )
        index = {
            "schema": "loomsci.formal.index.v1",
            "language": "en",
            "title": "LoomSci Formal",
            "updated_at": updated_at,
            "mechanism_count": len(mechanisms),
            "chapters": [
                {
                    "chapter_id": row["chapter_id"],
                    "title": row["title"],
                    "subtitle": row["subtitle"],
                    "part": row["part"],
                    "part_title": row["part_title"],
                    "order": row["order_index"],
                    "reading_minutes": row["reading_minutes"],
                    "status": row["translation_status"],
                }
                for row in chapter_rows
            ],
        }
        theorems_flat.sort(key=lambda theorem: (theorem["display_order"], theorem["id"]))
        theorems = {
            "schema": "loomsci.formal.theorems.v1",
            "language": "en",
            "updated_at": updated_at,
            "theorems": theorems_flat,
        }
        mechanisms_payload = {
            "schema": "loomsci.formal.mechanisms.v1",
            "language": "en",
            "updated_at": updated_at,
            "mechanisms": mechanisms,
        }
        return {
            "index": index,
            "theorems": theorems,
            "mechanisms": mechanisms_payload,
            "chapters": chapters,
            "mechanism_by_id": {m["mechanism_id"]: m for m in mechanisms},
            "law_by_id": {
                law["id"]: (mechanism, law)
                for mechanism in mechanisms
                for law in mechanism.get("laws", [])
            },
        }
    finally:
        connection.close()


def _reproduction_values(connection, reproduction_id: str) -> list[dict[str, Any]]:
    result = connection.execute(
        "SELECT label, value_json FROM reproduction_values "
        "WHERE reproduction_id=? ORDER BY order_index",
        (reproduction_id,),
    ).fetchall()
    values = []
    for row in result:
        value = _json(row["value_json"], {})
        values.append(value if isinstance(value, dict) else {"label": row["label"], "value": value})
    return values


def load_library(db_path: Path) -> dict[str, Any]:
    connection = connect(db_path)
    try:
        model_rows = rows(connection, "SELECT * FROM numerical_models ORDER BY model_id")
        claim_rows = rows(connection, "SELECT * FROM numerical_claims ORDER BY claim_id")
        run_rows = rows(connection, "SELECT * FROM numerical_runs ORDER BY run_id")
        output_rows = rows(connection, "SELECT * FROM run_outputs ORDER BY run_id, order_index, path")
        run_claim_rows = rows(connection, "SELECT * FROM run_claims")
        reproduction_rows = rows(connection, "SELECT * FROM reproductions ORDER BY reproduction_id")
        reproduction_claim_rows = rows(connection, "SELECT * FROM reproduction_claims")
        reproduction_run_rows = rows(connection, "SELECT * FROM reproduction_runs")
        source_rows = rows(connection, "SELECT * FROM sources ORDER BY source_id")
        theorem_status = {
            row["theorem_id"]: row["formal_status"]
            for row in connection.execute("SELECT theorem_id, formal_status FROM theorems")
        }
        claim_theorems: dict[str, list[str]] = {}
        for row in claim_rows:
            formal_refs = row["formal_refs"] if isinstance(row["formal_refs"], dict) else {}
            claim_theorems[row["claim_id"]] = list(formal_refs.get("theorem_ids", []))
        runs_by_claim: dict[str, list[str]] = {}
        for row in run_claim_rows:
            runs_by_claim.setdefault(row["claim_id"], []).append(row["run_id"])
        reproductions_by_claim: dict[str, list[str]] = {}
        for row in reproduction_claim_rows:
            reproductions_by_claim.setdefault(row["claim_id"], []).append(row["reproduction_id"])
        run_claims: dict[str, list[str]] = {}
        for row in run_claim_rows:
            run_claims.setdefault(row["run_id"], []).append(row["claim_id"])
        reproduction_claims: dict[str, list[str]] = {}
        for row in reproduction_claim_rows:
            reproduction_claims.setdefault(row["reproduction_id"], []).append(row["claim_id"])
        reproduction_runs: dict[str, list[str]] = {}
        for row in reproduction_run_rows:
            reproduction_runs.setdefault(row["reproduction_id"], []).append(row["run_id"])
        outputs_by_run: dict[str, list[dict[str, Any]]] = {}
        for row in output_rows:
            outputs_by_run.setdefault(row["run_id"], []).append(
                {"path": row["path"], "sha256": row["sha256"]}
            )

        models = []
        for row in model_rows:
            model = dict(row)
            model["source_refs"] = _source_refs(connection, "numerical_model", row["model_id"])
            models.append(model)

        claims = []
        for row in claim_rows:
            claim = dict(row)
            claim["source_refs"] = _source_refs(connection, "numerical_claim", row["claim_id"])
            claim["run_refs"] = runs_by_claim.get(row["claim_id"], [])
            claim["reproduction_refs"] = reproductions_by_claim.get(row["claim_id"], [])
            statuses = [theorem_status.get(item, "unstated") for item in claim_theorems.get(row["claim_id"], [])]
            if not statuses:
                formal_status = "unstated"
            elif set(statuses) == {"proved"}:
                formal_status = "proved"
            else:
                formal_status = "proof_open"
            run_statuses = [
                connection.execute(
                    "SELECT status FROM numerical_runs WHERE run_id=?", (run_id,)
                ).fetchone()["status"]
                for run_id in claim["run_refs"]
            ]
            if not run_statuses:
                numerical_status = "not_run"
            elif any(status != "passed" for status in run_statuses):
                numerical_status = "failed"
            else:
                numerical_status = "passed"
            repro_statuses = [
                connection.execute(
                    "SELECT status FROM reproductions WHERE reproduction_id=?",
                    (reproduction_id,),
                ).fetchone()["status"]
                for reproduction_id in claim["reproduction_refs"]
            ]
            order = {
                "not_attempted": 0, "partial": 1, "qualitative": 2,
                "quantitative": 3, "cross_checked": 4, "source_confirmed": 5,
            }
            reproduction_status = max(
                repro_statuses, key=lambda value: order.get(value, 0), default="not_attempted"
            )
            claim["status_axes"] = {
                "formal_status": formal_status,
                "numerical_status": numerical_status,
                "reproduction_status": reproduction_status,
                "source_review_status": claim.get("source_review_status", "pending"),
                "evidence_status": claim.get("evidence_status", "open"),
            }
            model = next((item for item in models if item["model_id"] == claim["model_id"]), {})
            claim["model_title"] = model.get("title", claim["model_id"])
            claims.append(claim)

        runs = []
        for row in run_rows:
            run = dict(row)
            run["claim_ids"] = run_claims.get(row["run_id"], [])
            run["outputs"] = outputs_by_run.get(row["run_id"], [])
            runs.append(run)

        reproductions = []
        for row in reproduction_rows:
            reproduction = dict(row)
            reproduction["claim_ids"] = reproduction_claims.get(row["reproduction_id"], [])
            reproduction["run_refs"] = reproduction_runs.get(row["reproduction_id"], [])
            reproduction["source_refs"] = _source_refs(
                connection, "reproduction", row["reproduction_id"]
            )
            reproduction["reference_values"] = _reproduction_values(
                connection, row["reproduction_id"]
            )
            reproduction["comparison"] = {
                "kind": row["comparison_kind"],
                "metric": row["comparison_metric"],
                "tolerance": row["tolerance"],
                "notes": row["comparison_notes"],
            }
            reproductions.append(reproduction)

        sources = [dict(row) for row in source_rows if row["kind"] == "source_card"]
        index = {
            "schema": "loomsci.numerical.index.v1",
            "language": "en",
            "model_count": len(models),
            "claim_count": len(claims),
            "run_count": len(runs),
            "reproduction_count": len(reproductions),
            "source_count": len(sources),
            "updated_at": max(
                (str(row["updated_at"]) for row in claim_rows if row["updated_at"]),
                default="",
            ),
        }
        return {
            "index": index,
            "models": models,
            "claims": claims,
            "runs": runs,
            "reproductions": reproductions,
            "sources": sources,
            "model_by_id": {item["model_id"]: item for item in models},
            "claim_by_id": {item["claim_id"]: item for item in claims},
            "run_by_id": {item["run_id"]: item for item in runs},
            "reproduction_by_id": {item["reproduction_id"]: item for item in reproductions},
            "source_by_id": {item["source_id"]: item for item in sources},
        }
    finally:
        connection.close()


def load_overlays(db_path: Path) -> dict[str, dict[str, Any]]:
    connection = connect(db_path)
    try:
        overlays: dict[str, dict[str, Any]] = {}
        translation_rows = rows(
            connection,
            "SELECT entity_type, entity_id, field, text FROM translations WHERE lang='zh-CN'",
        )
        for row in translation_rows:
            entity_type = row["entity_type"]
            entity_id = row["entity_id"]
            field = row["field"]
            text = row["text"]
            if entity_type == "chapter":
                overlay = overlays.setdefault(entity_id, {})
                overlay[field] = text
            elif entity_type == "chapter_section":
                if "::" not in entity_id:
                    continue
                chapter_id, section_id = entity_id.split("::", 1)
                overlay = overlays.setdefault(chapter_id, {})
                if field == "heading":
                    overlay.setdefault("section_titles", {})[section_id] = text
                elif field == "body_markdown":
                    overlay.setdefault("sections", {})[section_id] = text
            elif entity_type == "definition":
                chapter_id = connection.execute(
                    "SELECT chapter_id FROM definitions WHERE definition_id=?",
                    (entity_id,),
                ).fetchone()
                if chapter_id:
                    overlay = overlays.setdefault(chapter_id["chapter_id"], {})
                    overlay.setdefault("definitions", {})[entity_id] = text
            elif entity_type == "theorem":
                chapter_id = connection.execute(
                    "SELECT chapter_id FROM theorems WHERE theorem_id=?",
                    (entity_id,),
                ).fetchone()
                if chapter_id:
                    overlay = overlays.setdefault(chapter_id["chapter_id"], {})
                    if field == "statement_markdown":
                        overlay.setdefault("theorems", {})[entity_id] = text
                    elif field == "assumptions_json":
                        overlay.setdefault("theorem_assumptions", {})[entity_id] = _json(text, [])
            elif entity_type == "exercise":
                chapter_id = connection.execute(
                    "SELECT chapter_id FROM exercises WHERE exercise_id=?",
                    (entity_id,),
                ).fetchone()
                if chapter_id:
                    overlay = overlays.setdefault(chapter_id["chapter_id"], {})
                    overlay.setdefault("exercises", {})[entity_id] = text
            elif entity_type == "answer":
                chapter_id = connection.execute(
                    "SELECT chapter_id FROM exercises WHERE exercise_id=?",
                    (entity_id,),
                ).fetchone()
                if chapter_id:
                    overlay = overlays.setdefault(chapter_id["chapter_id"], {})
                    overlay.setdefault("answers", {})[entity_id] = text
            elif entity_type == "mechanism":
                overlay = overlays.setdefault(entity_id, {})
                if field == "title":
                    overlay["mechanism_title"] = text
                elif field == "conditions_json":
                    overlay["mechanism_conditions"] = _json(text, [])
            elif entity_type == "mechanism_object":
                if "::" not in entity_id:
                    continue
                mechanism_id, object_id = entity_id.split("::", 1)
                overlay = overlays.setdefault(mechanism_id, {})
                overlay.setdefault("mechanism_object_domains", {})[object_id] = text
        return overlays
    finally:
        connection.close()


def load_knowledge_cards(db_path: Path) -> list[dict[str, Any]]:
    connection = connect(db_path)
    try:
        cards = rows(
            connection,
            "SELECT * FROM knowledge_cards ORDER BY entered_at DESC, card_id",
        )
        zh_fields: dict[str, dict[str, str]] = {}
        for row in rows(
            connection,
            "SELECT entity_id, field, text FROM translations "
            "WHERE lang='zh-CN' AND entity_type='knowledge_card'",
        ):
            zh_fields.setdefault(row["entity_id"], {})[row["field"]] = row["text"]
        for card in cards:
            card["source_refs"] = _source_refs(
                connection, "knowledge_card", card["card_id"]
            )
            zh = zh_fields.get(card["card_id"], {})
            if zh.get("title"):
                card["title_zh"] = zh["title"]
            if zh.get("summary_markdown"):
                card["summary_markdown_zh"] = zh["summary_markdown"]
        return cards
    finally:
        connection.close()


def load_zh_numerics(db_path: Path) -> dict[str, dict[str, Any]]:
    connection = connect(db_path)
    try:
        overlays: dict[str, dict[str, Any]] = {}
        mapping = {
            "limitations_json": "limitations",
            "reproduction_limitations_json": "reproduction_limitations",
            "labels_json": "labels",
        }
        for row in rows(
            connection,
            "SELECT entity_id, field, text FROM translations "
            "WHERE lang='zh-CN' AND entity_type='numerical_claim'",
        ):
            overlay = overlays.setdefault(row["entity_id"], {})
            field = row["field"]
            if field in mapping:
                overlay[mapping[field]] = _json(
                    row["text"], {} if field == "labels_json" else []
                )
            else:
                overlay[field] = row["text"]
        return overlays
    finally:
        connection.close()


def load_editorial_pages(db_path: Path) -> dict[str, dict[str, Any]]:
    connection = connect(db_path)
    try:
        result: dict[str, dict[str, Any]] = {}
        for row in rows(connection, "SELECT * FROM editorial_pages ORDER BY page_id"):
            result[row["page_id"]] = row
        return result
    finally:
        connection.close()
