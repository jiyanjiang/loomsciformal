"""Deterministic R4a-1 transfer-matrix run for arXiv:2611.25051."""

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

from .model import count_length, jacobsthal_target

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "spin1_kitaev" / "runs"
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
        result = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], check=True, text=True, capture_output=True)
        commit = result.stdout.strip()
        status = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], check=True, text=True, capture_output=True)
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
    parser.add_argument("--config", type=Path, default=NUMERICS / "spin1_kitaev" / "configs" / "spin1_kitaev.json")
    args = parser.parse_args()
    config = json.loads(args.config.resolve().read_text(encoding="utf-8"))
    lengths = [int(value) for value in config["lengths"]]
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"spin1-kitaev-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    results: list[dict[str, Any]] = []
    sectors_l8: list[dict[str, Any]] = []
    for L in lengths:
        row = count_length(L, collect_sectors=(L == 8))
        if L == 8:
            sectors_l8 = row.pop("sectors")
        else:
            row.pop("sectors", None)
        results.append(row)

    errors = [row["abs_error"] for row in results]
    dim_ok = all(row["total_dimension"] == row["expected_dimension"] for row in results)
    count_ok = all(row["abs_error"] == 0 for row in results)
    max_delta = max(row["max_abs_delta"] for row in results)
    delta_ok = max_delta <= 2

    results_path = run_dir / "scaling.json"
    write_json(results_path, {"lengths": lengths, "results": results, "sectors_L8": sectors_l8})
    csv_path = run_dir / "scaling.csv"
    with csv_path.open("w", encoding="utf-8") as handle:
        handle.write("L,total_chiral_index,jacobsthal_target,abs_error,total_dimension,expected_dimension,max_abs_delta\n")
        for row in results:
            handle.write(
                f"{row['L']},{row['total_chiral_index']},{row['jacobsthal_target']},{row['abs_error']},"
                f"{row['total_dimension']},{row['expected_dimension']},{row['max_abs_delta']}\n"
            )
    sectors_path = run_dir / "sectors_L8.json"
    write_json(sectors_path, {"L": 8, "sector_count": len(sectors_l8), "sectors": sectors_l8})
    outputs = [
        {"path": str(results_path.relative_to(ROOT)), "sha256": sha256_file(results_path)},
        {"path": str(csv_path.relative_to(ROOT)), "sha256": sha256_file(csv_path)},
        {"path": str(sectors_path.relative_to(ROOT)), "sha256": sha256_file(sectors_path)},
    ]
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    validation = [
        {
            "against": "Jacobsthal chiral-index count N_L=(2^(L+1)+1)/3",
            "metric": "max_abs_error",
            "value": float(max(errors)),
            "tolerance": 0,
            "status": "passed" if count_ok else "failed",
        },
        {
            "against": "sector-dimension sum equals full 3^L Hilbert space",
            "metric": "max_abs_error",
            "value": float(max(abs(row["total_dimension"] - row["expected_dimension"]) for row in results)),
            "tolerance": 0,
            "status": "passed" if dim_ok else "failed",
        },
        {
            "against": "sector chiral index magnitude at most two",
            "metric": "max_abs_delta",
            "value": float(max_delta),
            "tolerance": 2,
            "status": "passed" if delta_ok else "failed",
        },
    ]
    all_passed = all(item["status"] == "passed" for item in validation)
    manifest = {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "spin1-kitaev-transfer-matrix-chiral-index",
            "method_family": "other",
            "implementation": "exact enumeration of all 2^L bond-charge sectors; 3x3 transfer matrices T(+/-) and D=diag(1,1,-1); sum |Delta_w| for L=4..16; L=8 sector-resolved table",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && PYTHONPATH=. .venv/bin/python -m spin1_kitaev.run --config spin1_kitaev/configs/spin1_kitaev.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": "not required (integer transfer matrices)",
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {"lengths": lengths},
        "units": {"L": "1", "sector_dimension": "1", "chiral_index": "1"},
        "seeds": [0],
        "convergence": {
            "criterion": "exact finite-state transfer-matrix enumeration; no iterative solver",
            "value": {"max_abs_count_error": max(errors), "max_abs_delta": max_delta, "max_L": max(lengths)},
            "status": "exact" if all_passed else "failed",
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
    for row in results:
        print(f"L={row['L']}: N={row['total_chiral_index']} target={row['jacobsthal_target']} dim={row['total_dimension']} max|Delta|={row['max_abs_delta']}")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
