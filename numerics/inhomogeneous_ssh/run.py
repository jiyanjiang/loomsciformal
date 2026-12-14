"""Deterministic R1b run for arXiv:2608.11021v2 zero-mode scaling.

Usage (from the numerics directory):
    PYTHONPATH=. .venv/bin/python -m inhomogeneous_ssh.run --config inhomogeneous_ssh/configs/inhomogeneous_ssh.json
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

from .model import evaluate_size, fit_scaling

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "inhomogeneous_ssh" / "runs"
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=NUMERICS / "inhomogeneous_ssh" / "configs" / "inhomogeneous_ssh.json",
    )
    parser.add_argument("--tolerance", type=float, default=None)
    args = parser.parse_args()
    config_path = args.config.resolve()
    config = json.loads(config_path.read_text(encoding="utf-8"))
    p = float(config["p"])
    alpha = float(config["alpha"])
    sizes = [int(N) for N in config["sizes"]]
    tolerance = float(args.tolerance if args.tolerance is not None else config["tolerance"])
    residual_tolerance = float(config.get("residual_tolerance", 1e-10))
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"inhomogeneous-ssh-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    results = [evaluate_size(N, p, alpha, residual_tolerance) for N in sizes]
    fit = fit_scaling(sizes, p, alpha)
    exponent_ok = fit["abs_exponent_error"] <= tolerance
    residual_ok = all(item["residual_status"] == "passed" for item in results)
    norm_ok = all(item["norm_status"] == "passed" for item in results)

    cases_path = run_dir / "cases.json"
    write_json(cases_path, {"parameters": {"p": p, "alpha": alpha, "sizes": sizes}, "cases": results, "fit": fit})
    scaling_path = run_dir / "scaling.csv"
    with scaling_path.open("w", encoding="utf-8") as handle:
        handle.write("N,n_sites,xi_rms,xi_formula,relative_extension_error,zero_mode_residual,mean_over_N\n")
        for item in results:
            handle.write(
                f"{item['N']},{item['n_sites']},{item['xi_rms']:.12f},{item['xi_formula']:.12f},"
                f"{item['relative_extension_error']:.12e},{item['zero_mode_residual']:.3e},{item['mean_over_N']:.12f}\n"
            )
    outputs = [
        {"path": str(cases_path.relative_to(ROOT)), "sha256": sha256_file(cases_path)},
        {"path": str(scaling_path.relative_to(ROOT)), "sha256": sha256_file(scaling_path)},
    ]
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    validation = [
        {
            "against": "log-log scaling exponent target 1/2",
            "metric": "abs_exponent_error",
            "value": fit["abs_exponent_error"],
            "tolerance": tolerance,
            "status": "passed" if exponent_ok else "failed",
        },
        {
            "against": "exact lattice zero-mode residual H psi = 0",
            "metric": "max_abs_residual",
            "value": max(float(item["zero_mode_residual"]) for item in results),
            "tolerance": residual_tolerance,
            "status": "passed" if residual_ok else "failed",
        },
        {
            "against": "normalized zero mode",
            "metric": "max_abs_norm_error",
            "value": max(abs(float(item["zero_mode_norm"]) - 1.0) for item in results),
            "tolerance": 1e-10,
            "status": "passed" if norm_ok else "failed",
        },
    ]
    all_passed = all(item["status"] == "passed" for item in validation)
    manifest = {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "inhomogeneous-ssh-zero-mode",
            "method_family": "exact_diagonalization",
            "implementation": "exact lattice zero-mode recurrence Eq. (A4), sparse Hamiltonian residual; fit log xi vs log N",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && PYTHONPATH=. .venv/bin/python -m inhomogeneous_ssh.run --config inhomogeneous_ssh/configs/inhomogeneous_ssh.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {
            "p": p,
            "alpha": alpha,
            "sizes": sizes,
            "tolerance": tolerance,
            "residual_tolerance": residual_tolerance,
        },
        "units": {"N": "1", "p": "1", "alpha": "1", "xi": "unit cells (a=1)"},
        "seeds": [0],
        "convergence": {
            "criterion": "finite-size exact lattice zero mode; no iterative solver",
            "value": None,
            "status": "exact",
        },
        "outputs": outputs,
        "validation": validation,
        "results": results,
        "fit": fit,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if all_passed else "failed",
    }
    write_json(run_dir / "manifest.json", manifest)
    write_json(LIBRARY_RUNS / f"{run_id}.json", manifest)
    print(f"run_id: {run_id}")
    print(f"status: {manifest['status']}")
    print(f"exponent: {fit['exponent']:.9f} (abs error {fit['abs_exponent_error']:.9f})")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
