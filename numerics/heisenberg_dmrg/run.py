"""Run the N2 finite-DMRG pilot.

Usage (from the ``numerics`` directory):

    python3 -m heisenberg_dmrg.run --config heisenberg_dmrg/configs/heisenberg_dmrg.json
"""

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
import scipy
import tenpy

from .dmrg import run_dmrg
from .model import exact_ground_energy

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "heisenberg_dmrg" / "runs"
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
        result = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            check=True,
            text=True,
            capture_output=True,
        )
        commit = result.stdout.strip()
        status = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain"],
            check=True,
            text=True,
            capture_output=True,
        )
        return f"{commit}-dirty" if status.stdout.strip() else commit
    except Exception:
        return "unknown"


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_config(path: Path) -> dict[str, Any]:
    config = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(config.get("cases"), list) or not config["cases"]:
        raise SystemExit(f"{path}: cases must be a non-empty list")
    return config


def evaluate_case(case: dict[str, Any], tolerance: float, ed_cache: dict[int, float]) -> dict[str, Any]:
    n_sites = int(case["N"])
    J = float(case.get("J", 1.0))
    chi_max = int(case["chi_max"])
    if n_sites not in ed_cache:
        ed_cache[n_sites] = exact_ground_energy(n_sites, J)
    ed_energy = ed_cache[n_sites]
    dmrg_result = run_dmrg(n_sites=n_sites, J=J, chi_max=chi_max)
    energy = dmrg_result["energy"]
    abs_error = abs(energy - ed_energy)
    variational_gap = energy - ed_energy
    validations = [
        {
            "against": "exact diagonalization",
            "metric": "abs_energy_error",
            "value": abs_error,
            "tolerance": tolerance,
            "status": "passed" if abs_error <= tolerance else "failed",
        },
        {
            "against": "variational lower bound",
            "metric": "energy_minus_ed",
            "value": variational_gap,
            "tolerance": tolerance,
            "status": "passed" if variational_gap >= -tolerance else "failed",
        },
        {
            "against": "truncation control",
            "metric": "max_truncation_error",
            "value": dmrg_result["max_truncation_error"],
            "tolerance": 1e-6,
            "status": "passed" if dmrg_result["max_truncation_error"] <= 1e-6 else "failed",
        },
    ]
    status = "passed" if all(item["status"] == "passed" for item in validations) else "failed"
    return {
        **dmrg_result,
        "ed_energy": ed_energy,
        "abs_energy_error": abs_error,
        "energy_minus_ed": variational_gap,
        "validations": validations,
        "status": status,
    }


def build_manifest(
    config: dict[str, Any],
    run_id: str,
    results: list[dict[str, Any]],
    outputs: list[dict[str, Any]],
    tolerance: float,
    commit: str,
) -> dict[str, Any]:
    all_passed = all(case["status"] == "passed" for case in results)
    validation = [
        {
            "against": f"N={case['n_sites']}, chi={case['chi_max']}",
            "metric": "abs_energy_error",
            "value": case["abs_energy_error"],
            "tolerance": tolerance,
            "status": case["status"],
        }
        for case in results
    ]
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    max_truncation = max(case["max_truncation_error"] for case in results)
    return {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "heisenberg-dmrg",
            "method_family": "tensor_network",
            "implementation": "TeNPy finite-system DMRG with Sz conservation",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && python3 -m heisenberg_dmrg.run --config heisenberg_dmrg/configs/heisenberg_dmrg.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "tenpy": tenpy.__version__,
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {
            "tolerance": tolerance,
            "case_count": len(results),
            "cases": config["cases"],
        },
        "units": {
            "N": "1",
            "J": "energy",
            "chi_max": "1",
        },
        "seeds": [0],
        "convergence": {
            "criterion": "DMRG energy/entropy thresholds and bond-dimension sweep",
            "value": max_truncation,
            "status": "converged" if all_passed else "failed",
        },
        "outputs": outputs,
        "validation": validation,
        "results": results,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if all_passed else "failed",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=NUMERICS / "heisenberg_dmrg" / "configs" / "heisenberg_dmrg.json",
        help="JSON run configuration",
    )
    parser.add_argument("--tolerance", type=float, default=1e-8)
    args = parser.parse_args()
    config = load_config(args.config.resolve())
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"heisenberg-dmrg-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    ed_cache: dict[int, float] = {}
    results = [evaluate_case(case, args.tolerance, ed_cache) for case in config["cases"]]
    cases_path = run_dir / "cases.json"
    write_json(cases_path, results)
    table_path = run_dir / "dmrg.csv"
    with table_path.open("w", encoding="utf-8") as handle:
        handle.write("N,J,chi_max,energy,ed_energy,abs_energy_error,max_chi,max_trunc_err,status\n")
        for case in results:
            handle.write(
                f"{case['n_sites']},{case['J']},{case['chi_max']},{case['energy']},"
                f"{case['ed_energy']},{case['abs_energy_error']},{case['max_bond_dimension']},"
                f"{case['max_truncation_error']},{case['status']}\n"
            )
    outputs = [
        {"path": str(table_path.relative_to(ROOT)), "sha256": sha256_file(table_path)},
        {"path": str(cases_path.relative_to(ROOT)), "sha256": sha256_file(cases_path)},
    ]
    manifest = build_manifest(
        config=config,
        run_id=run_id,
        results=results,
        outputs=outputs,
        tolerance=args.tolerance,
        commit=commit,
    )
    write_json(run_dir / "manifest.json", manifest)
    write_json(LIBRARY_RUNS / f"{run_id}.json", manifest)
    print(f"run_id: {run_id}")
    print(f"status: {manifest['status']}")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    return 0 if manifest["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
