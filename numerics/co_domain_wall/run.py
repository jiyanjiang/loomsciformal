"""Run the N3.2 SI-unit Co domain-wall paper-table benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

from .llg import relax_co_wall

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "co_domain_wall" / "runs"
LIBRARY_RUNS = ROOT / "library" / "runs"
REQUIREMENTS = NUMERICS / "requirements.txt"
TOLERANCE = 0.02


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_commit() -> str:
    try:
        commit = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            check=True, text=True, capture_output=True,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain"],
            check=True, text=True, capture_output=True,
        ).stdout.strip()
        return f"{commit}-dirty" if status else commit
    except Exception:
        return "unknown"


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def material_set_by_id(config: dict[str, Any], set_id: str) -> dict[str, Any]:
    for item in config["material_sets"]:
        if item["set_id"] == set_id:
            return item
    raise KeyError(set_id)


def evaluate_case(config: dict[str, Any], case: dict[str, Any]) -> dict[str, Any]:
    material = material_set_by_id(config, case["set_id"])
    direction = case["direction"]
    exchange_A = float(material[f"A_{direction}"])
    anisotropy_K = float(config["anisotropy_K"])
    paper_delta = float(material["delta_paper_nm"][direction])
    result = relax_co_wall(
        n_cells=int(case["N"]),
        exchange_A=exchange_A,
        anisotropy_K=anisotropy_K,
        dt=float(case["dt"]),
        steps=int(case["steps"]),
    )
    relative_error = abs(float(result["delta_nm"]) - paper_delta) / paper_delta
    analytic_relative_error = abs(float(result["delta_nm"]) - float(result["delta_analytic_nm"])) / float(result["delta_analytic_nm"])
    validations = [
        {
            "against": f"Moreno et al. (2016) Table II: {material['parameter_set']} {direction} = {paper_delta:.2f} nm",
            "metric": "relative_error",
            "value": round(relative_error, 12),
            "tolerance": TOLERANCE,
            "status": "passed" if relative_error <= TOLERANCE else "failed",
        },
        {
            "against": "analytic Bloch width delta = pi sqrt(A/K)",
            "metric": "relative_error_analytic",
            "value": round(analytic_relative_error, 12),
            "tolerance": TOLERANCE,
            "status": "passed" if analytic_relative_error <= TOLERANCE else "failed",
        },
        {
            "against": "analytic tanh profile",
            "metric": "max_profile_deviation",
            "value": round(float(result["max_profile_deviation"]), 12),
            "tolerance": 0.02,
            "status": "passed" if float(result["max_profile_deviation"]) <= 0.02 else "failed",
        },
    ]
    return {
        "case_id": case["case_id"],
        "set_id": material["set_id"],
        "parameter_set": material["parameter_set"],
        "direction": direction,
        "role": case.get("role", "paper"),
        "delta_paper_nm": paper_delta,
        "relative_error": round(relative_error, 12),
        **result,
        "validations": validations,
        "status": "passed" if all(item["status"] == "passed" for item in validations) else "failed",
    }


def convergence_validation(results: list[dict[str, Any]]) -> dict[str, Any]:
    mesh = [
        item for item in results
        if item["role"] == "mesh" and item["set_id"] == "turek" and item["direction"] == "xy"
    ]
    mesh.sort(key=lambda item: int(item["n_cells"]))
    mesh_change = None
    if len(mesh) >= 2:
        mesh_change = max(
            abs(float(mesh[0]["delta_nm"]) - float(item["delta_nm"]))
            for item in mesh[1:]
        )
    time_cases = [
        item for item in results
        if item["role"] == "time_step" and item["set_id"] == "turek" and item["direction"] == "xy"
    ]
    reference = next(
        (item for item in results if item["case_id"] == "turek-xy-N128"),
        None,
    )
    time_change = None
    if reference is not None and time_cases:
        time_change = max(
            abs(float(reference["delta_nm"]) - float(item["delta_nm"]))
            for item in time_cases
        )
    mesh_ok = mesh_change is not None and mesh_change <= 0.5
    time_ok = time_change is not None and time_change <= 0.02
    return {
        "against": "mesh refinement (N=64,128,256) and time-step refinement at N=128",
        "metric": "max_delta_change_nm",
        "value": None if mesh_change is None or time_change is None else max(mesh_change, time_change),
        "tolerance": 0.5,
        "status": "passed" if mesh_ok and time_ok else "failed",
    }


def build_manifest(
    config: dict[str, Any],
    run_id: str,
    results: list[dict[str, Any]],
    outputs: list[dict[str, Any]],
    commit: str,
) -> dict[str, Any]:
    validations = [item for case in results for item in case["validations"]]
    convergence = convergence_validation(results)
    validations.append(convergence)
    all_passed = all(item["status"] != "failed" for item in validations)
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    return {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "co-domain-wall-si-1d",
            "method_family": "micromagnetics",
            "implementation": "explicit RK4 LLG (N3.1 kernel) with SI wall-width/energy scaling; exchange + easy-axis anisotropy only",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && python3 -m co_domain_wall.run --config co_domain_wall/configs/co_domain_wall.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {
            "case_count": len(results),
            "cases": config["cases"],
            "material_sets": config["material_sets"],
            "anisotropy_K": config["anisotropy_K"],
            "length": 20.0,
            "delta0": 1.6,
            "alpha": 0.5,
        },
        "units": {
            "length": "nm, scaled by sqrt(A/K)",
            "energy_per_area": "J/m2, scaled by sqrt(AK)",
            "magnetization": "normalized |m| = 1",
            "exchange_A": "J/m",
            "anisotropy_K": "J/m3",
            "time": "reduced LLG time",
        },
        "seeds": [0],
        "convergence": {
            "criterion": "mesh refinement at N=64,128,256 and time-step refinement at N=128; width change in nm",
            "value": convergence["value"],
            "status": "converged" if all_passed else "failed",
        },
        "outputs": outputs,
        "validation": validations,
        "results": results,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if all_passed else "failed",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=NUMERICS / "co_domain_wall" / "configs" / "co_domain_wall.json",
    )
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"co-domain-wall-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    results = [evaluate_case(config, case) for case in config["cases"]]
    cases_path = run_dir / "cases.json"
    write_json(cases_path, results)

    profile_path = run_dir / "profiles.csv"
    with profile_path.open("w", encoding="utf-8") as handle:
        handle.write("case_id,N,dt,index,x_nm,mz,analytic_mz\n")
        for case in results:
            for index, (x_nm, mz, analytic) in enumerate(zip(case["x_nm"], case["mz"], case["analytic_mz"])):
                handle.write(f"{case['case_id']},{case['n_cells']},{case['dt']},{index},{x_nm},{mz},{analytic}\n")

    paper_path = run_dir / "paper_table.csv"
    with paper_path.open("w", encoding="utf-8") as handle:
        handle.write("set_id,parameter_set,direction,A_J_m,K_J_m3,delta_paper_nm\n")
        for material in config["material_sets"]:
            for direction in ("xy", "z"):
                handle.write(
                    f"{material['set_id']},{material['parameter_set']},{direction},"
                    f"{material[f'A_{direction}']},{config['anisotropy_K']},"
                    f"{material['delta_paper_nm'][direction]}\n"
                )

    outputs = [
        {"path": str(cases_path.relative_to(ROOT)), "sha256": sha256_file(cases_path)},
        {"path": str(profile_path.relative_to(ROOT)), "sha256": sha256_file(profile_path)},
        {"path": str(paper_path.relative_to(ROOT)), "sha256": sha256_file(paper_path)},
    ]
    manifest = build_manifest(config, run_id, results, outputs, commit)
    write_json(run_dir / "manifest.json", manifest)
    write_json(LIBRARY_RUNS / f"{run_id}.json", manifest)
    print(f"run_id: {run_id}")
    print(f"status: {manifest['status']}")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    for case in results:
        print(f"  {case['case_id']}: delta = {case['delta_nm']:.4f} nm, paper = {case['delta_paper_nm']:.2f} nm, rel = {case['relative_error']:.2e}")
    return 0 if manifest["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
