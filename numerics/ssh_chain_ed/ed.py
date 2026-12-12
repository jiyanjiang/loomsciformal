"""Dense exact diagonalization and validation for the finite SSH chain."""

from __future__ import annotations

from typing import Any

import numpy as np

from .model import (
    chiral_operator,
    expected_v0_spectrum,
    max_zero_mode_edge_weight,
    ssh_chain_hamiltonian,
    zero_mode_count,
)


def evaluate_case(M: int, v: float, w: float, tolerance: float = 1e-10) -> dict[str, Any]:
    """Diagonalize one parameter point and return a compact evidence record."""
    hamiltonian = ssh_chain_hamiltonian(M, v, w)
    gamma = chiral_operator(M)
    eigenvalues, eigenvectors = np.linalg.eigh(hamiltonian)
    eigenvalues = np.sort(eigenvalues)

    hermitian_error = float(np.max(np.abs(hamiltonian - hamiltonian.T)))
    chiral_error = float(np.max(np.abs(gamma @ hamiltonian @ gamma + hamiltonian)))
    zero_count = zero_mode_count(eigenvalues, tolerance)
    expected_zero_count = 2 if abs(v) <= tolerance else 0
    edge_weight = max_zero_mode_edge_weight(eigenvectors, eigenvalues, tolerance)

    spectrum_error = None
    if abs(v) <= tolerance:
        expected = np.array(expected_v0_spectrum(M, w), dtype=float)
        spectrum_error = float(np.max(np.abs(eigenvalues - expected)))

    validations: list[dict[str, Any]] = [
        {
            "against": "Hermitian matrix",
            "metric": "max_abs_asymmetry",
            "value": hermitian_error,
            "tolerance": tolerance,
            "status": "passed" if hermitian_error <= tolerance else "failed",
        },
        {
            "against": "chiral symmetry Gamma H Gamma = -H",
            "metric": "max_abs_residual",
            "value": chiral_error,
            "tolerance": tolerance,
            "status": "passed" if chiral_error <= tolerance else "failed",
        },
        {
            "against": "expected zero-mode count",
            "metric": "absolute_count_error",
            "value": abs(zero_count - expected_zero_count),
            "tolerance": 0.0,
            "status": "passed" if zero_count == expected_zero_count else "failed",
        },
    ]

    if spectrum_error is not None:
        validations.append(
            {
                "against": "analytic v=0 spectrum",
                "metric": "max_abs_eigenvalue_error",
                "value": spectrum_error,
                "tolerance": tolerance,
                "status": "passed" if spectrum_error <= tolerance else "failed",
            }
        )
        validations.append(
            {
                "against": "edge localization of zero modes",
                "metric": "max_zero_mode_edge_weight",
                "value": edge_weight,
                "tolerance": 0.0,
                "status": "passed" if abs(edge_weight - 1.0) <= tolerance else "failed",
            }
        )

    case_status = "passed" if all(item["status"] == "passed" for item in validations) else "failed"
    nonzero_gap = float(np.min(np.abs(eigenvalues))) if expected_zero_count == 0 else 0.0

    return {
        "M": M,
        "v": v,
        "w": w,
        "n_sites": 2 * M + 2,
        "eigenvalues": [round(float(value), 12) for value in eigenvalues],
        "zero_mode_count": zero_count,
        "expected_zero_mode_count": expected_zero_count,
        "max_zero_mode_edge_weight": round(float(edge_weight), 12),
        "min_abs_nonzero_eigenvalue": round(float(nonzero_gap), 12),
        "validations": validations,
        "status": case_status,
    }
