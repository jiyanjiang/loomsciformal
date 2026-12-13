#!/usr/bin/env python3
"""Build and validate the LoomSci numerical library layer.

This script is intentionally dependency-free. The JSON Schemas under
``schemas/`` are the public contract; this script performs the required
referential-integrity checks needed for the static site and agent data.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "library"
DATA = ROOT / "data" / "en"
OUT = DATA / "library"
FACTS = ROOT / "data" / "facts"
FEEDBACK = DATA / "feedback"
CONTENT = ROOT / "content" / "en"
LLMS = ROOT / "llms.txt"

ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
VALID_REPRODUCTION = {
    "not_attempted",
    "partial",
    "qualitative",
    "quantitative",
    "cross_checked",
    "source_confirmed",
}
REPRODUCTION_ORDER = {
    "not_attempted": 0,
    "partial": 1,
    "qualitative": 2,
    "quantitative": 3,
    "cross_checked": 4,
    "source_confirmed": 5,
}
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")


class BuildError(RuntimeError):
    pass


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise BuildError(message)


def require_id(value: Any, label: str) -> str:
    require(isinstance(value, str) and bool(ID_RE.fullmatch(value)), f"{label}: invalid id {value!r}")
    return value


def require_string(value: Any, label: str) -> str:
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected non-empty string")
    return value


def require_list(value: Any, label: str, min_items: int = 0) -> list[Any]:
    require(isinstance(value, list), f"{label}: expected list")
    require(len(value) >= min_items, f"{label}: expected at least {min_items} item(s)")
    return value


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ensure_no_cjk(text: str, label: str) -> None:
    match = CJK_RE.search(text)
    require(match is None, f"{label}: generated numerical data must not contain CJK text")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ensure_no_cjk(text, str(path))
    path.write_text(text, encoding="utf-8")


def validate_sources(
    source_refs: list[Any],
    references: dict[str, Any],
    source_ids: set[str],
    label: str,
) -> None:
    for ref in source_refs:
        require_string(ref, f"{label}: source_ref")
        require(ref in references or ref in source_ids, f"{label}: unknown source_ref {ref}")


def load_collection(name: str) -> dict[str, dict[str, Any]]:
    directory = LIBRARY / name
    directory.mkdir(parents=True, exist_ok=True)
    records: dict[str, dict[str, Any]] = {}
    id_key = {
        "models": "model_id",
        "claims": "claim_id",
        "runs": "run_id",
        "reproductions": "reproduction_id",
        "sources": "source_id",
    }[name]
    for path in sorted(directory.glob("*.json")):
        record = load_json(path)
        record_id = require_id(record.get(id_key), f"{path}: {id_key}")
        require(record_id not in records, f"{path}: duplicate {id_key} {record_id}")
        records[record_id] = record
    return records


def validate_model(model: dict[str, Any], chapter_ids: set[str], theorem_ids: set[str], references: dict[str, Any], source_ids: set[str]) -> None:
    label = f"model {model.get('model_id')}"
    require(model.get("schema") == "loomsci.numerical.model.v1", f"{label}: invalid schema")
    require_string(model.get("title"), f"{label}: title")
    require(model.get("system_type") in {"quantum_lattice", "classical_spin", "continuum", "other"}, f"{label}: system_type")
    require_string(model.get("degrees_of_freedom"), f"{label}: degrees_of_freedom")
    require_string(model.get("boundary_conditions"), f"{label}: boundary_conditions")
    require_string(model.get("regime"), f"{label}: regime")
    require_list(model.get("parameters"), f"{label}: parameters", 1)
    require_list(model.get("approximations"), f"{label}: approximations", 1)
    formal_refs = require_list(model.get("formal_refs"), f"{label}: formal_refs", 1)
    for ref in formal_refs:
        require(ref in chapter_ids or ref in theorem_ids, f"{label}: unknown formal_ref {ref}")
    validate_sources(require_list(model.get("source_refs"), f"{label}: source_refs", 1), references, source_ids, label)


def validate_claim(
    claim: dict[str, Any],
    models: dict[str, dict[str, Any]],
    theorem_by_id: dict[str, dict[str, Any]],
    reproductions: dict[str, dict[str, Any]],
    references: dict[str, Any],
    source_ids: set[str],
) -> None:
    label = f"claim {claim.get('claim_id')}"
    require(claim.get("schema") == "loomsci.numerical.claim.v1", f"{label}: invalid schema")
    require(claim.get("model_id") in models, f"{label}: unknown model_id")
    require_string(claim.get("title"), f"{label}: title")
    require_id(claim.get("page_slug"), f"{label}: page_slug")
    require_string(claim.get("statement"), f"{label}: statement")
    require_string(claim.get("observable"), f"{label}: observable")
    require_string(claim.get("regime"), f"{label}: regime")
    formal_refs = claim.get("formal_refs")
    require(isinstance(formal_refs, dict), f"{label}: formal_refs must be an object")
    theorem_ids = require_list(formal_refs.get("theorem_ids"), f"{label}: theorem_ids")
    declarations = require_list(formal_refs.get("lean_declarations"), f"{label}: lean_declarations")
    for theorem_id in theorem_ids:
        require(theorem_id in theorem_by_id, f"{label}: unknown theorem_id {theorem_id}")
    require(len(declarations) == len(theorem_ids), f"{label}: declaration/theorem count mismatch")
    for declaration in declarations:
        require_string(declaration, f"{label}: lean declaration")
    for ref in require_list(claim.get("run_refs"), f"{label}: run_refs"):
        require_string(ref, f"{label}: run_ref")
    for ref in require_list(claim.get("reproduction_refs"), f"{label}: reproduction_refs"):
        require(ref in reproductions, f"{label}: unknown reproduction_ref {ref}")
    validate_sources(require_list(claim.get("source_refs"), f"{label}: source_refs", 1), references, source_ids, label)
    require_list(claim.get("limitations"), f"{label}: limitations", 1)
    columns = claim.get("result_columns")
    if columns is not None:
        require_list(columns, f"{label}: result_columns", 1)
        for column in columns:
            require(isinstance(column, dict), f"{label}: result column must be an object")
            require_string(column.get("key"), f"{label}: result column key")
            require_string(column.get("label"), f"{label}: result column label")
            require(column.get("format", "text") in {"text", "number", "scientific", "status"}, f"{label}: result column format")
    require(claim.get("source_review_status", "pending") in {"pending", "reviewed", "flagged"}, f"{label}: source_review_status")
    require(claim.get("evidence_status", "open") in {"open", "partial", "supported", "confirmed"}, f"{label}: evidence_status")


def validate_run(run: dict[str, Any], models: dict[str, dict[str, Any]], claims: dict[str, dict[str, Any]]) -> None:
    label = f"run {run.get('run_id')}"
    require(run.get("schema") == "loomsci.numerical.run.v1", f"{label}: invalid schema")
    require(run.get("model_id") in models, f"{label}: unknown model_id")
    for claim_id in require_list(run.get("claim_ids"), f"{label}: claim_ids", 1):
        require(claim_id in claims, f"{label}: unknown claim_id {claim_id}")
    method = run.get("method")
    require(isinstance(method, dict), f"{label}: method must be an object")
    require(method.get("method_family") in {
        "exact_diagonalization",
        "tensor_network",
        "quantum_monte_carlo",
        "classical_monte_carlo",
        "spin_dynamics",
        "micromagnetics",
        "pde_fem",
        "other",
    }, f"{label}: method_family")
    for key in ("method_id", "implementation"):
        require_string(method.get(key), f"{label}: method.{key}")
    code = run.get("code")
    require(isinstance(code, dict), f"{label}: code must be an object")
    for key in ("repo", "commit", "entrypoint"):
        require_string(code.get(key), f"{label}: code.{key}")
    environment = run.get("environment")
    require(isinstance(environment, dict), f"{label}: environment must be an object")
    for key in ("python", "platform", "dependency_lock_sha256"):
        require_string(environment.get(key), f"{label}: environment.{key}")
    require(isinstance(run.get("parameters"), dict) and run["parameters"], f"{label}: parameters")
    require(isinstance(run.get("units"), dict) and run["units"], f"{label}: units")
    require_list(run.get("seeds"), f"{label}: seeds")
    convergence = run.get("convergence")
    require(isinstance(convergence, dict), f"{label}: convergence")
    require_string(convergence.get("criterion"), f"{label}: convergence.criterion")
    require(convergence.get("status") in {"exact", "converged", "not_applicable", "failed"}, f"{label}: convergence.status")
    outputs = require_list(run.get("outputs"), f"{label}: outputs", 1)
    for output in outputs:
        require(isinstance(output, dict), f"{label}: output must be an object")
        path = require_string(output.get("path"), f"{label}: output.path")
        digest = require_string(output.get("sha256"), f"{label}: output.sha256")
        output_path = ROOT / path
        require(output_path.exists(), f"{label}: missing output {path}")
        require(sha256_file(output_path) == digest, f"{label}: output hash mismatch {path}")
    validation = require_list(run.get("validation"), f"{label}: validation", 1)
    for item in validation:
        require(isinstance(item, dict), f"{label}: validation item must be an object")
        require(item.get("status") in {"passed", "failed", "not_applicable"}, f"{label}: validation.status")
    require_list(run.get("results"), f"{label}: results", 1)
    require_string(run.get("created_at"), f"{label}: created_at")
    require(run.get("status") in {"passed", "failed"}, f"{label}: status")


def validate_reproduction(
    reproduction: dict[str, Any],
    claims: dict[str, dict[str, Any]],
    references: dict[str, Any],
    source_ids: set[str],
) -> None:
    label = f"reproduction {reproduction.get('reproduction_id')}"
    require(reproduction.get("schema") == "loomsci.numerical.reproduction.v1", f"{label}: invalid schema")
    require_string(reproduction.get("title"), f"{label}: title")
    validate_sources(require_list(reproduction.get("source_refs"), f"{label}: source_refs", 1), references, source_ids, label)
    for claim_id in require_list(reproduction.get("claim_ids"), f"{label}: claim_ids", 1):
        require(claim_id in claims, f"{label}: unknown claim_id {claim_id}")
    require_string(reproduction.get("target"), f"{label}: target")
    for ref in require_list(reproduction.get("run_refs"), f"{label}: run_refs"):
        require_string(ref, f"{label}: run_ref")
    comparison = reproduction.get("comparison")
    require(isinstance(comparison, dict), f"{label}: comparison")
    require(comparison.get("kind") in {
        "analytic", "formal", "independent_method", "paper_figure", "paper_table", "other"
    }, f"{label}: comparison.kind")
    require_string(comparison.get("metric"), f"{label}: comparison.metric")
    require(isinstance(comparison.get("tolerance"), (int, float)), f"{label}: comparison.tolerance")
    require(reproduction.get("status") in VALID_REPRODUCTION, f"{label}: status")
    require_list(reproduction.get("limitations"), f"{label}: limitations", 1)


def enrich(
    models: dict[str, dict[str, Any]],
    claims: dict[str, dict[str, Any]],
    runs: dict[str, dict[str, Any]],
    reproductions: dict[str, dict[str, Any]],
    theorem_by_id: dict[str, dict[str, Any]],
) -> None:
    runs_by_claim: dict[str, list[str]] = {claim_id: [] for claim_id in claims}
    for run_id, run in runs.items():
        for claim_id in run["claim_ids"]:
            runs_by_claim.setdefault(claim_id, [])
            if run_id not in runs_by_claim[claim_id]:
                runs_by_claim[claim_id].append(run_id)

    reproduction_by_claim: dict[str, list[str]] = {claim_id: [] for claim_id in claims}
    for reproduction_id, reproduction in reproductions.items():
        for claim_id in reproduction["claim_ids"]:
            reproduction_by_claim.setdefault(claim_id, []).append(reproduction_id)

    for claim_id, claim in claims.items():
        run_refs = list(dict.fromkeys([*claim.get("run_refs", []), *runs_by_claim.get(claim_id, [])]))
        claim["run_refs"] = run_refs
        formal_statuses = {
            theorem_by_id[theorem_id].get("formal_status")
            for theorem_id in claim["formal_refs"]["theorem_ids"]
        }
        if not formal_statuses:
            formal_status = "unstated"
        elif formal_statuses == {"proved"}:
            formal_status = "proved"
        else:
            formal_status = "proof_open"

        if not run_refs:
            numerical_status = "not_run"
        elif any(runs[run_id].get("status") != "passed" for run_id in run_refs):
            numerical_status = "failed"
        else:
            numerical_status = "passed"

        relevant_reproductions = [
            reproductions[reproduction_id]
            for reproduction_id in reproduction_by_claim.get(claim_id, [])
        ]
        if not relevant_reproductions:
            reproduction_status = "not_attempted"
        else:
            reproduction_status = max(
                (item.get("status", "not_attempted") for item in relevant_reproductions),
                key=lambda item: REPRODUCTION_ORDER.get(item, 0),
            )

        claim["status_axes"] = {
            "formal_status": formal_status,
            "numerical_status": numerical_status,
            "reproduction_status": reproduction_status,
            "source_review_status": claim.get("source_review_status", "pending"),
            "evidence_status": claim.get("evidence_status", "open"),
        }
        claim["model_title"] = models[claim["model_id"]]["title"]

    for reproduction in reproductions.values():
        linked_runs: list[str] = []
        for claim_id in reproduction["claim_ids"]:
            for run_id in claims[claim_id]["run_refs"]:
                if run_id not in linked_runs:
                    linked_runs.append(run_id)
        reproduction["run_refs"] = linked_runs


def validate_source(source: dict[str, Any]) -> None:
    label = f"source {source.get('source_id')}"
    require(source.get("schema") == "loomsci.source.v1", f"{label}: invalid schema")
    require_string(source.get("title"), f"{label}: title")
    require_list(source.get("authors"), f"{label}: authors", 1)
    require_string(source.get("url"), f"{label}: url")
    require(source.get("source_type") in {"paper", "book", "review", "dataset", "software", "other"}, f"{label}: source_type")
    require(isinstance(source.get("year"), int), f"{label}: year")
    require(isinstance(source.get("identifiers"), dict), f"{label}: identifiers")
    require(source.get("review_status") in {"pending", "reviewed", "flagged"}, f"{label}: review_status")


def write_fact_layer(
    models_list: list[dict[str, Any]],
    claims_list: list[dict[str, Any]],
    runs_list: list[dict[str, Any]],
    reproductions_list: list[dict[str, Any]],
    sources_list: list[dict[str, Any]],
    updated_at: str,
) -> None:
    if FACTS.exists():
        shutil.rmtree(FACTS)
    if FEEDBACK.exists():
        shutil.rmtree(FEEDBACK)

    fact_models = []
    for model in models_list:
        fact_models.append(
            {
                "model_id": model["model_id"],
                "title": model["title"],
                "system_type": model["system_type"],
                "degrees_of_freedom": model["degrees_of_freedom"],
                "parameters": model["parameters"],
                "boundary_conditions": model["boundary_conditions"],
                "regime": model["regime"],
                "approximations": model["approximations"],
                "formal_refs": model["formal_refs"],
                "source_refs": model["source_refs"],
            }
        )

    fact_claims = []
    feedback_pages: dict[str, Any] = {}
    for claim in claims_list:
        feedback_id = claim["claim_id"]
        views = {
            "en": f"/formal/data/en/library/claims/{claim['claim_id']}.json",
            "zh": f"/formal/zh/numerics/{claim['page_slug']}/",
        }
        fact_claims.append(
            {
                "claim_id": claim["claim_id"],
                "model_id": claim["model_id"],
                "page_slug": claim["page_slug"],
                "observable": claim["observable"],
                "regime": claim["regime"],
                "formal_refs": claim["formal_refs"],
                "run_refs": claim["run_refs"],
                "reproduction_refs": claim["reproduction_refs"],
                "source_refs": claim["source_refs"],
                "status_axes": claim["status_axes"],
                "limitations": claim["limitations"],
                "result_columns": claim.get("result_columns", []),
                "feedback_id": feedback_id,
                "views": views,
            }
        )
        feedback_pages[feedback_id] = {
            "feedback_id": feedback_id,
            "type": "numerical_claim",
            "title": claim["title"],
            "model_id": claim["model_id"],
            "claim_id": claim["claim_id"],
            "run_ids": claim["run_refs"],
            "urls": views,
            "issue_title_prefix": "[Formal]",
        }

    fact_reproductions = []
    for reproduction in reproductions_list:
        fact_reproductions.append(
            {
                "reproduction_id": reproduction["reproduction_id"],
                "source_refs": reproduction["source_refs"],
                "claim_ids": reproduction["claim_ids"],
                "run_refs": reproduction["run_refs"],
                "comparison": reproduction["comparison"],
                "status": reproduction["status"],
            }
        )

    index = {
        "schema": "loomsci.facts.index.v1",
        "updated_at": updated_at,
        "model_count": len(fact_models),
        "claim_count": len(fact_claims),
        "run_count": len(runs_list),
        "reproduction_count": len(fact_reproductions),
        "source_count": len(sources_list),
        "models": "/formal/data/facts/library/models.json",
        "claims": "/formal/data/facts/library/claims.json",
        "runs": "/formal/data/facts/library/runs.json",
        "reproductions": "/formal/data/facts/library/reproductions.json",
        "sources": "/formal/data/facts/library/sources.json",
        "views": {
            "en": "/formal/data/en/library/index.json",
            "zh": "/formal/zh/numerics/",
        },
        "feedback": "/formal/data/en/feedback/index.json",
    }
    write_json(FACTS / "index.json", index)
    write_json(FACTS / "library" / "models.json", {"schema": "loomsci.facts.models.v1", "updated_at": updated_at, "models": fact_models})
    write_json(FACTS / "library" / "claims.json", {"schema": "loomsci.facts.claims.v1", "updated_at": updated_at, "claims": fact_claims})
    write_json(FACTS / "library" / "runs.json", {"schema": "loomsci.facts.runs.v1", "updated_at": updated_at, "runs": runs_list})
    write_json(FACTS / "library" / "reproductions.json", {"schema": "loomsci.facts.reproductions.v1", "updated_at": updated_at, "reproductions": fact_reproductions})
    write_json(FACTS / "library" / "sources.json", {"schema": "loomsci.facts.sources.v1", "updated_at": updated_at, "sources": sources_list})
    write_json(
        FEEDBACK / "index.json",
        {
            "schema": "loomsci.feedback.index.v1",
            "repo": "jiyanjiang/loomsciformal",
            "issue_url": "https://github.com/jiyanjiang/loomsciformal/issues/new",
            "discussions_url": "https://github.com/jiyanjiang/loomsciformal/discussions",
            "labels": ["formal-feedback"],
            "pages": feedback_pages,
        },
    )


def build() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    references = load_json(CONTENT / "references.json").get("references", {})
    theorems_doc = load_json(DATA / "theorems.json")
    theorem_by_id = {theorem["id"]: theorem for theorem in theorems_doc["theorems"]}
    index_doc = load_json(DATA / "index.json")
    chapter_ids = {chapter["chapter_id"] for chapter in index_doc["chapters"]}

    models = load_collection("models")
    claims = load_collection("claims")
    runs = load_collection("runs")
    reproductions = load_collection("reproductions")
    sources = load_collection("sources")

    require(models, "no models found")
    require(claims, "no claims found")

    for source in sources.values():
        validate_source(source)
    source_ids = set(sources)
    for model in models.values():
        validate_model(model, chapter_ids, set(theorem_by_id), references, source_ids)
    for claim in claims.values():
        validate_claim(claim, models, theorem_by_id, reproductions, references, source_ids)
    for run in runs.values():
        validate_run(run, models, claims)
    for reproduction in reproductions.values():
        validate_reproduction(reproduction, claims, references, source_ids)

    enrich(models, claims, runs, reproductions, theorem_by_id)

    dates = [str(index_doc.get("updated_at"))] if index_doc.get("updated_at") else []
    dates.extend(run["created_at"][:10] for run in runs.values())
    updated_at = max(dates) if dates else "unknown"

    models_list = sorted(models.values(), key=lambda item: item["model_id"])
    claims_list = sorted(claims.values(), key=lambda item: item["claim_id"])
    runs_list = sorted(runs.values(), key=lambda item: item["run_id"])
    reproductions_list = sorted(reproductions.values(), key=lambda item: item["reproduction_id"])
    sources_list = sorted(sources.values(), key=lambda item: item["source_id"])

    index = {
        "schema": "loomsci.numerical.index.v1",
        "language": "en",
        "updated_at": updated_at,
        "model_count": len(models_list),
        "claim_count": len(claims_list),
        "run_count": len(runs_list),
        "reproduction_count": len(reproductions_list),
        "source_count": len(sources_list),
        "models": "/formal/data/en/library/models.json",
        "claims": "/formal/data/en/library/claims.json",
        "runs": "/formal/data/en/library/runs.json",
        "reproductions": "/formal/data/en/library/reproductions.json",
        "sources": "/formal/data/en/library/sources.json",
        "html": "/formal/numerics/",
    }
    write_json(OUT / "index.json", index)
    write_json(OUT / "models.json", {"schema": "loomsci.numerical.models.v1", "language": "en", "updated_at": updated_at, "models": models_list})
    write_json(OUT / "claims.json", {"schema": "loomsci.numerical.claims.v1", "language": "en", "updated_at": updated_at, "claims": claims_list})
    write_json(OUT / "runs.json", {"schema": "loomsci.numerical.runs.v1", "language": "en", "updated_at": updated_at, "runs": runs_list})
    write_json(OUT / "reproductions.json", {"schema": "loomsci.numerical.reproductions.v1", "language": "en", "updated_at": updated_at, "reproductions": reproductions_list})
    write_json(OUT / "sources.json", {"schema": "loomsci.sources.v1", "language": "en", "updated_at": updated_at, "sources": sources_list})
    for model in models_list:
        write_json(OUT / "models" / f"{model['model_id']}.json", model)
    for claim in claims_list:
        write_json(OUT / "claims" / f"{claim['claim_id']}.json", claim)
    for run in runs_list:
        write_json(OUT / "runs" / f"{run['run_id']}.json", run)
    for reproduction in reproductions_list:
        write_json(OUT / "reproductions" / f"{reproduction['reproduction_id']}.json", reproduction)
    for source in sources_list:
        write_json(OUT / "sources" / f"{source['source_id']}.json", source)

    write_fact_layer(models_list, claims_list, runs_list, reproductions_list, sources_list, updated_at)

    llms = LLMS.read_text(encoding="utf-8")
    marker = "## Numerical layer"
    if marker not in llms:
        llms += f"""

{marker}
- /formal/numerics/
- /formal/data/en/library/index.json
- /formal/data/en/library/models.json
- /formal/data/en/library/claims.json
- /formal/data/en/library/runs.json
- /formal/data/en/library/reproductions.json
- /formal/data/en/library/sources.json
"""
        for source in sources_list:
            llms += f"- /formal/data/en/library/sources/{source['source_id']}.json\n"
        for claim in claims_list:
            llms += f"- /formal/data/en/library/claims/{claim['claim_id']}.json\n"
        for run in runs_list:
            llms += f"- /formal/data/en/library/runs/{run['run_id']}.json\n"
    ensure_no_cjk(llms, str(LLMS))
    LLMS.write_text(llms, encoding="utf-8")

    print(f"fact claims: {len(claims_list)}")
    print(f"numerical models: {index['model_count']}")
    print(f"numerical claims: {index['claim_count']}")
    print(f"numerical runs: {index['run_count']}")
    print(f"reproductions: {index['reproduction_count']}")
    print(f"output: {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(build())
    except BuildError as exc:
        print(f"library build failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
