"""Run the first LoomSci numerical vertical slice.

Usage (from the ``numerics`` directory):

    python3 -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json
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

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover - exercised by the user environment
    raise SystemExit(
        "NumPy is required. Install it with: python3 -m pip install -r numerics/requirements.txt"
    ) from exc

from .ed import evaluate_case

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "ssh_chain_ed" / "runs"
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


def build_manifest(
    config: dict[str, Any],
    config_path: Path,
    run_id: str,
    run_dir: Path,
    results: list[dict[str, Any]],
    outputs: list[dict[str, Any]],
    tolerance: float,
    commit: str,
) -> dict[str, Any]:
    all_passed = all(case["status"] == "passed" for case in results)
    validation = []
    for case in results:
        numeric_errors = [
            float(item["value"])
            for item in case["validations"]
            if item.get("metric")
            in {
                "max_abs_asymmetry",
                "max_abs_residual",
                "max_abs_eigenvalue_error",
            }
        ]
        validation.append(
            {
                "against": f"M={case['M']}, v={case['v']}, w={case['w']}",
                "metric": "max_abs_hermiticity_chiral_spectrum_error",
                "value": max(numeric_errors) if numeric_errors else None,
                "tolerance": tolerance,
                "status": case["status"],
            }
        )

    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"
    return {
        "schema": "loomsci.numerical.run.v1",
        "run_id": run_id,
        "model_id": config["model_id"],
        "claim_ids": list(config["claim_ids"]),
        "method": {
            "method_id": "ssh-chain-ed",
            "method_family": "exact_diagonalization",
            "implementation": "numpy.linalg.eigh on the dense real symmetric Hamiltonian",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && python3 -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {
            "tolerance": tolerance,
            "case_count": len(results),
            "cases": config["cases"],
        },
        "units": {
            "M": "1",
            "v": "energy",
            "w": "energy",
        },
        "seeds": [0],
        "convergence": {
            "criterion": "dense exact diagonalization; no iterative convergence parameter",
            "value": None,
            "status": "exact",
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
        default=NUMERICS / "ssh_chain_ed" / "configs" / "ssh_chain_ed.json",
        help="JSON run configuration",
    )
    parser.add_argument(
        "--tolerance",
        type=float,
        default=1e-10,
        help="validation tolerance",
    )
    args = parser.parse_args()
    config_path = args.config.resolve()
    config = load_config(config_path)
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"ssh-chain-ed-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    results = [
        evaluate_case(
            M=int(case["M"]),
            v=float(case["v"]),
            w=float(case["w"]),
            tolerance=args.tolerance,
        )
        for case in config["cases"]
    ]

    cases_path = run_dir / "cases.json"
    write_json(cases_path, results)
    spectrum_path = run_dir / "spectrum.csv"
    with spectrum_path.open("w", encoding="utf-8") as handle:
        handle.write("M,v,w,index,eigenvalue\n")
        for case in results:
            for index, eigenvalue in enumerate(case["eigenvalues"]):
                handle.write(f"{case['M']},{case['v']},{case['w']},{index},{eigenvalue}\n")

    outputs = [
        {
            "path": str(spectrum_path.relative_to(ROOT)),
            "sha256": sha256_file(spectrum_path),
        },
        {
            "path": str(cases_path.relative_to(ROOT)),
            "sha256": sha256_file(cases_path),
        },
    ]
    manifest = build_manifest(
        config=config,
        config_path=config_path,
        run_id=run_id,
        run_dir=run_dir,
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
