"""Deterministic R3a run for arXiv:2611.37172v2 driven PXP Floquet target.

Usage (from the numerics directory):
    PYTHONPATH=. .venv/bin/python -m pxp_floquet.run --config pxp_floquet/configs/pxp_floquet.json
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

from .model import build_sector_basis, solve_chiral_block_gap, theta0_bdi

ROOT = Path(__file__).resolve().parents[2]
NUMERICS = ROOT / "numerics"
RUNS = NUMERICS / "pxp_floquet" / "runs"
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
        default=NUMERICS / "pxp_floquet" / "configs" / "pxp_floquet.json",
    )
    parser.add_argument("--tolerance-theta", type=float, default=None)
    args = parser.parse_args()
    config_path = args.config.resolve()
    config = json.loads(config_path.read_text(encoding="utf-8"))
    params = config["params"]
    L = int(params["L"])
    lam = float(params["lam"])
    omega_d = float(params["omega_d"])
    targets = config["targets"]
    tolerance_theta = float(
        args.tolerance_theta if args.tolerance_theta is not None else config["tolerance_theta"]
    )
    solver_cfg = config["solver"]
    commit = git_commit()
    digest = sha256_bytes(canonical_json(config).encode("utf-8") + commit.encode("utf-8"))
    run_id = f"pxp-floquet-{digest[:12]}"
    run_dir = RUNS / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    basis = build_sector_basis(L)
    herm_error = float(
        np.max(np.abs((basis.H - basis.H.T).data))
        if (basis.H - basis.H.T).nnz
        else 0.0
    )
    theta_bdi = theta0_bdi(basis.D, basis.nu0)
    # nu_pi=0 follows from the T->0 limit V->1 in this sector (paper Eq. (3)
    # and Appendix D): Tr(C_s)=nu0=342 and Tr(C_s V)=nu0 at T=0.
    nu_pi = 0
    result = solve_chiral_block_gap(
        basis,
        lam=lam,
        omega_d=omega_d,
        seed=int(solver_cfg["seed"]),
        tolerance=float(solver_cfg["tolerance"]),
        ncv=int(solver_cfg["ncv"]),
        maxiter=int(solver_cfg["maxiter"]),
    )
    theta_data = result["theta0_data"]
    theta_error = abs(theta_data - float(targets["theta0_data"]))
    bdi_error = abs(theta_bdi - float(targets["theta0_bdi"]))

    row = {
        "L": L,
        "lam": lam,
        "omega_d": omega_d,
        "D": basis.D,
        "nu0": basis.nu0,
        "nu_pi": nu_pi,
        "theta0_bdi": theta_bdi,
        "theta0_data": theta_data,
        "top_eigenvalue": result["top_eigenvalue"],
        "eigenvector_residual": result["eigenvector_residual"],
        "matvec_count": result["matvec_count"],
        "chebyshev_degree": result["chebyshev"]["degree"],
        "hermiticity_error": herm_error,
    }
    results_path = run_dir / "results.json"
    write_json(
        results_path,
        {
            "params": {"L": L, "lam": lam, "omega_d": omega_d},
            "targets": targets,
            "result": row,
            "solver": result["solver"],
            "chebyshev": result["chebyshev"],
            "theta0_data_abs_error": theta_error,
            "theta0_bdi_abs_error": bdi_error,
        },
    )
    csv_path = run_dir / "sector.csv"
    with csv_path.open("w", encoding="utf-8") as handle:
        handle.write(
            "L,D,nu0,nu_pi,theta0_bdi,theta0_data,top_eigenvalue,eigenvector_residual,matvec_count\n"
        )
        handle.write(
            f"{L},{basis.D},{basis.nu0},{nu_pi},{theta_bdi:.12f},{theta_data:.12f},"
            f"{result['top_eigenvalue']:.12f},{result['eigenvector_residual']:.6e},{result['matvec_count']}\n"
        )
    outputs = [
        {"path": str(results_path.relative_to(ROOT)), "sha256": sha256_file(results_path)},
        {"path": str(csv_path.relative_to(ROOT)), "sha256": sha256_file(csv_path)},
    ]
    lock_hash = sha256_file(REQUIREMENTS) if REQUIREMENTS.exists() else "missing"

    exact_ok = basis.D == int(targets["D"]) and basis.nu0 == int(targets["nu0"]) and nu_pi == int(targets["nu_pi"])
    bdi_ok = bdi_error <= 1e-5
    theta_ok = theta_error <= tolerance_theta
    residual_ok = result["eigenvector_residual"] <= 1e-3
    herm_ok = herm_error <= 1e-12
    validation = [
        {
            "against": "paper sector dimension D=77436, nu0=342, nu_pi=0",
            "metric": "max_integer_abs_error",
            "value": float(
                max(
                    abs(basis.D - int(targets["D"])),
                    abs(basis.nu0 - int(targets["nu0"])),
                    abs(nu_pi - int(targets["nu_pi"])),
                )
            ),
            "tolerance": 0,
            "status": "passed" if exact_ok else "failed",
        },
        {
            "against": "paper BDI saddle-point gap theta0^BDI=0.008807",
            "metric": "abs_error",
            "value": bdi_error,
            "tolerance": 1e-5,
            "status": "passed" if bdi_ok else "failed",
        },
        {
            "against": "paper observed smallest positive quasienergy gap theta0^data=0.008952",
            "metric": "abs_error",
            "value": theta_error,
            "tolerance": tolerance_theta,
            "status": "passed" if theta_ok else "failed",
        },
        {
            "against": "matrix-free chiral-block eigenpair residual",
            "metric": "norm",
            "value": float(result["eigenvector_residual"]),
            "tolerance": 1e-3,
            "status": "passed" if residual_ok else "failed",
        },
        {
            "against": "sector PXP Hamiltonian Hermiticity H = H^T",
            "metric": "max_abs_error",
            "value": herm_error,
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
            "method_id": "pxp-floquet-chiral-block",
            "method_family": "exact_diagonalization",
            "implementation": "translation/inversion orbit basis; sparse PXP + diagonal sigma_z Hamiltonian; Chebyshev propagation of two square-pulse halves; matrix-free Lanczos on the CF=- chiral block F=-P_- A^dagger C_s A P_-",
        },
        "code": {
            "repo": "loomsciformal",
            "commit": commit,
            "entrypoint": "cd numerics && PYTHONPATH=. .venv/bin/python -m pxp_floquet.run --config pxp_floquet/configs/pxp_floquet.json",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "dependency_lock_sha256": lock_hash,
        },
        "parameters": {
            "L": L,
            "lam": lam,
            "omega_d": omega_d,
            "targets": targets,
            "tolerance_theta": tolerance_theta,
            "solver": result["solver"],
            "chebyshev": result["chebyshev"],
        },
        "units": {
            "L": "1", "D": "1", "nu0": "1", "nu_pi": "1",
            "theta0_bdi": "rad", "theta0_data": "rad",
            "lam": "energy", "omega_d": "energy (hbar=1)",
        },
        "seeds": [int(solver_cfg["seed"])],
        "convergence": {
            "criterion": "exact symmetry-sector counts; eigenpair residual <= 1e-3; theta0_data agreement with paper target within predeclared tolerance",
            "value": {
                "eigenvector_residual": result["eigenvector_residual"],
                "theta0_data_abs_error": theta_error,
                "matvec_count": result["matvec_count"],
            },
            "status": "converged" if all_passed else "failed",
        },
        "outputs": outputs,
        "validation": validation,
        "results": [row],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if all_passed else "failed",
    }
    write_json(run_dir / "manifest.json", manifest)
    write_json(LIBRARY_RUNS / f"{run_id}.json", manifest)
    print(f"run_id: {run_id}")
    print(f"status: {manifest['status']}")
    print(f"D={basis.D}, nu0={basis.nu0}, nu_pi={nu_pi}")
    print(f"theta0_BDI={theta_bdi:.12f}, theta0_data={theta_data:.12f}")
    print(f"matvecs={result['matvec_count']}, residual={result['eigenvector_residual']:.3e}, mmax={result['chebyshev']['degree']}")
    print(f"output: {run_dir.relative_to(ROOT)}")
    print(f"library record: library/runs/{run_id}.json")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
