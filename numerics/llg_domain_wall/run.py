"""Run the N3.1 reduced-unit 1D LLG domain-wall benchmark."""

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

from .llg import relax_domain_wall

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "llg_domain_wall" / "runs"
LIBRARY_RUNS = ROOT / "library" / "runs"
REQUIREMENTS = NUMERICS / "requirements.txt"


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


def evaluate_case(case: dict[str, Any]) -> dict[str, Any]:
    result = relax_domain_wall(
        n_cells=int(case["N"]),
        dt=float(case["dt"]),
        steps=int(case["steps"]),
    )
    case_id = f"N{result['n_cells']}-dt{result['dt']:g}"
    validations = [
        {
            "against": "analytic wall width Delta=1",
            "metric": "abs_delta_error",
            "value": result["delta_error"],
            "tolerance": 0.02,
            "status": "passed" if result["delta_error"] <= 0.02 else "failed",
        },
        {
            "against": "analytic wall energy sigma=4",
            "metric": "abs_energy_error",
            "value": result["energy_error"],
            "tolerance": 0.02,
            "status": "passed" if result["energy_error"] <= 0.02 else "failed",
        },
        {
            "against": "analytic profile tanh(x-x0)",
            "metric": "max_profile_deviation",
            "value": result["max_profile_deviation"],
            "tolerance": 0.02,
            "status": "passed" if result["max_profile_deviation"] <= 0.02 else "failed",
        },
    ]
    return {
        "case_id": case_id,
        **result,
        "validations": validations,
        "status": "passed" if all(item["status"] == "passed" for item in validations) else "failed",
    }


def time_step_validation(results: list[dict[str, Any]]) -> dict[str, Any]:
    same_n = [item for item in results if item["n_cells"] == 128]
    if len(same_n) < 2:
        return {
            "against": "time-step convergence at N=128",
            "metric": "delta_and_energy_change",
            "value": None,
            "tolerance": 1e-6,
            "status": "not_applicable",
        }
    same_n.sort(key=lambda item: item["dt"])
    delta_change = abs(same_n[0]["delta_fit"] - same_n[-1]["delta_fit"])
    energy_change = abs(same_n[0]["energy_per_area"] - same_n[-1]["energy_per_area"])
    value = max(delta_change, energy_change)
    return {
        "against": "time-step convergence at N=128",
        "metric": "max_delta_and_energy_change",
        "value": value,
        "tolerance": 1e-6,
        "status": "passed" if value <= 1e-6 else "failed",
    }


def build_manifest(
    config: dict[str, Any],
    run_id: str,
    results: list[dict[str, Any]],
    outputs: list[dict[str, Any]],
    commit: str,
) -> dict[str, Any]:
    validations = [item for case in results for item in case["validations"]]
    validations.append(time_step_validation(results))
    all_passed = all(item["status"] != "failed" for item in validations)
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    return {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "llg-domain-wall-1d",
            "method_family": "micromagnetics",
            "implementation": "explicit RK4 LLG in reduced units; exchange + easy-axis anisotropy only",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && python3 -m llg_domain_wall.run --config llg_domain_wall/configs/llg_domain_wall.json",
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
            "length": 20.0,
            "delta0": 1.6,
            "alpha": 0.5,
            "exchange_A": 1.0,
            "anisotropy_K": 1.0,
        },
        "units": {
            "length": "wall-width units Delta = sqrt(A/K)",
            "energy_per_area": "4 sqrt(A K)",
            "magnetization": "normalized |m| = 1",
            "time": "reduced LLG time",
        },
        "seeds": [0],
        "convergence": {
            "criterion": "fixed total reduced time; width/energy change under dt refinement",
            "value": time_step_validation(results)["value"],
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
        default=NUMERICS / "llg_domain_wall" / "configs" / "llg_domain_wall.json",
    )
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"llg-domain-wall-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    results = [evaluate_case(case) for case in config["cases"]]
    cases_path = run_dir / "cases.json"
    write_json(cases_path, results)

    profile_path = run_dir / "profiles.csv"
    with profile_path.open("w", encoding="utf-8") as handle:
        handle.write("case_id,N,dt,index,x,mz,analytic_mz\n")
        for case in results:
            for index, (x, mz, analytic) in enumerate(zip(case["x"], case["mz"], case["analytic_mz"])):
                handle.write(f"{case['case_id']},{case['n_cells']},{case['dt']},{index},{x},{mz},{analytic}\n")

    outputs = [
        {"path": str(cases_path.relative_to(ROOT)), "sha256": sha256_file(cases_path)},
        {"path": str(profile_path.relative_to(ROOT)), "sha256": sha256_file(profile_path)},
    ]
    manifest = build_manifest(config, run_id, results, outputs, commit)
    write_json(run_dir / "manifest.json", manifest)
    write_json(LIBRARY_RUNS / f"{run_id}.json", manifest)
    print(f"run_id: {run_id}")
    print(f"status: {manifest['status']}")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    return 0 if manifest["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
