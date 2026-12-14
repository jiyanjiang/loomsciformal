"""Deterministic R2a run for arXiv:2612.09703v1 dice-lattice magnon Chern numbers.

Usage (from the numerics directory):
    PYTHONPATH=. .venv/bin/python -m dice_magnon.run --config dice_magnon/configs/dice_magnon.json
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

from .model import (
    ETA,
    evaluate_mesh,
    exchange_coefficients,
    fhs_chern_numbers,
    hamiltonian_and_derivatives_k,
)

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "dice_magnon" / "runs"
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


def hermiticity_error(params: dict[str, float], sample_points: list[tuple[float, float]]) -> float:
    coeffs = exchange_coefficients(params)
    worst = 0.0
    for kx, ky in sample_points:
        H, _dx, _dy = hamiltonian_and_derivatives_k(kx, ky, coeffs)
        worst = max(worst, float(np.max(np.abs(H - H.conj().T))))
    return worst


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=NUMERICS / "dice_magnon" / "configs" / "dice_magnon.json",
    )
    parser.add_argument("--tolerance", type=float, default=None)
    args = parser.parse_args()
    config_path = args.config.resolve()
    config = json.loads(config_path.read_text(encoding="utf-8"))
    params = {key: float(value) for key, value in config["params"].items()}
    meshes = [int(value) for value in config["meshes"]]
    target = [int(value) for value in config["target_chern"]]
    tolerance = float(args.tolerance if args.tolerance is not None else config["tolerance"])
    fhs_mesh = int(config.get("fhs_mesh", min(24, max(meshes))))
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"dice-magnon-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    results: list[dict[str, Any]] = []
    for mesh in meshes:
        evaluation = evaluate_mesh(mesh, params)
        raw = evaluation["chern_integrals"]
        max_error = max(abs(raw[index] - target[index]) for index in range(3))
        row = dict(evaluation)
        row.update(
            {
                "chern_1": raw[0],
                "chern_2": raw[1],
                "chern_3": raw[2],
                "max_abs_error_vs_target": max_error,
                "chern_sum": float(sum(raw)),
                "target_rounded_match": evaluation["chern_rounded"] == target,
            }
        )
        results.append(row)

    finest = results[-1]
    fhs = fhs_chern_numbers(fhs_mesh, params)
    fhs_max_error = max(abs(fhs[index] - target[index]) for index in range(3))
    coeffs = exchange_coefficients(params)
    herm_err = hermiticity_error(params, [(0.0, 0.0), (0.4, 0.25), (-1.1, 0.7)])

    convergence_path = run_dir / "chern_convergence.json"
    write_json(
        convergence_path,
        {
            "params": params,
            "coefficients": coeffs,
            "target_chern": target,
            "tolerance": tolerance,
            "results": results,
            "fhs_mesh": fhs_mesh,
            "fhs_chern": fhs,
            "fhs_max_abs_error_vs_target": fhs_max_error,
        },
    )
    csv_path = run_dir / "chern_convergence.csv"
    with csv_path.open("w", encoding="utf-8") as handle:
        handle.write(
            "mesh_size,chern_1,chern_2,chern_3,max_abs_error_vs_target,chern_sum,"
            "direct_gap_1,direct_gap_2,global_gap_1,global_gap_2,middle_band_width\n"
        )
        for row in results:
            handle.write(
                f"{row['mesh_size']},{row['chern_1']:.12f},{row['chern_2']:.12f},{row['chern_3']:.12f},"
                f"{row['max_abs_error_vs_target']:.12e},{row['chern_sum']:.12e},"
                f"{row['direct_gaps'][0]:.12f},{row['direct_gaps'][1]:.12f},"
                f"{row['global_gaps'][0]:.12f},{row['global_gaps'][1]:.12f},"
                f"{row['middle_band_width']:.12f}\n"
            )
    outputs = [
        {"path": str(convergence_path.relative_to(ROOT)), "sha256": sha256_file(convergence_path)},
        {"path": str(csv_path.relative_to(ROOT)), "sha256": sha256_file(csv_path)},
    ]
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    target_ok = finest["chern_rounded"] == target and finest["max_abs_error_vs_target"] <= tolerance
    sum_ok = abs(finest["chern_sum"]) <= 1e-6
    fhs_ok = fhs_max_error <= 1e-6
    herm_ok = herm_err <= 1e-12
    validation = [
        {
            "against": "paper Fig. 5 / Sec. III C ordered magnon Chern tuple (2,-3,1)",
            "metric": "max_abs_error",
            "value": float(finest["max_abs_error_vs_target"]),
            "tolerance": tolerance,
            "status": "passed" if target_ok else "failed",
        },
        {
            "against": "positive-band Chern sum zero",
            "metric": "abs_chern_sum",
            "value": abs(float(finest["chern_sum"])),
            "tolerance": 1e-6,
            "status": "passed" if sum_ok else "failed",
        },
        {
            "against": "gauge-invariant FHS metric-normalized link-variable cross-check",
            "metric": "max_abs_error",
            "value": float(fhs_max_error),
            "tolerance": 1e-6,
            "status": "passed" if fhs_ok else "failed",
        },
        {
            "against": "Bogoliubov matrix Hermiticity H_k = H_k^dagger",
            "metric": "max_abs_error",
            "value": float(herm_err),
            "tolerance": 1e-12,
            "status": "passed" if herm_ok else "failed",
        },
    ]
    all_passed = all(item["status"] == "passed" for item in validation)
    manifest = {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "dice-magnon-bdg-chern",
            "method_family": "exact_diagonalization",
            "implementation": "6x6 bosonic BdG D_k=eta H_k; analytic velocity vertices Eq. (9); Eq. (10) Berry curvature integrated on periodic q1,q2 meshes; FHS metric-normalized link-variable cross-check",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && PYTHONPATH=. .venv/bin/python -m dice_magnon.run --config dice_magnon/configs/dice_magnon.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {
            **params,
            "meshes": meshes,
            "target_chern": target,
            "tolerance": tolerance,
            "fhs_mesh": fhs_mesh,
        },
        "units": {
            "J": "E0", "K": "E0", "Gamma": "E0", "Gamma_prime": "E0",
            "hbar": "E0 S (dimensionless)", "k": "1/a", "a": "1 in R_mu",
            "Chern_number": "1",
        },
        "seeds": [0],
        "convergence": {
            "criterion": "integer Chern tuple stable on increasing periodic q-meshes and FHS link-variable cross-check",
            "value": {
                "finest_mesh": finest["mesh_size"],
                "chern": [finest["chern_1"], finest["chern_2"], finest["chern_3"]],
                "rounded": finest["chern_rounded"],
                "max_abs_error_vs_target": finest["max_abs_error_vs_target"],
                "fhs_mesh": fhs_mesh,
                "fhs_chern": fhs,
            },
            "status": "converged" if target_ok and fhs_ok else "failed",
        },
        "outputs": outputs,
        "validation": validation,
        "results": results,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if all_passed else "failed",
    }
    write_json(run_dir / "manifest.json", manifest)
    write_json(LIBRARY_RUNS / f"{run_id}.json", manifest)
    print(f"run_id: {run_id}")
    print(f"status: {manifest['status']}")
    print(
        "finest chern: "
        f"({finest['chern_1']:.9f}, {finest['chern_2']:.9f}, {finest['chern_3']:.9f}) "
        f"-> {tuple(finest['chern_rounded'])}"
    )
    print(f"max_abs_error: {finest['max_abs_error_vs_target']:.9e}")
    print(f"FHS {fhs_mesh}: ({fhs[0]:.9f}, {fhs[1]:.9f}, {fhs[2]:.9f})")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
