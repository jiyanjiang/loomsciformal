"""SI-unit 1D Co Bloch-wall benchmark.

The model is the N3.1 exchange + easy-axis anisotropy energy,

    E = integral [ A (dm/dx)^2 + K (1 - m_z^2) ] dx,

with a 180-degree wall and fixed -z / +z boundary spins.  For a Bloch wall,

    Delta = sqrt(A/K),    delta = pi Delta,    sigma = 4 sqrt(A K).

The numerical kernel works in wall-width units; this module supplies the SI
scaling and the Table II reference values from Moreno et al. (2016).
"""

from __future__ import annotations

import math
from typing import Any

ANISOTROPY_K = 0.53e6  # J/m3, HCP Co value used by Moreno et al. (2016)

MATERIAL_SETS: tuple[dict[str, Any], ...] = (
    {
        "set_id": "turek",
        "parameter_set": "Turek et al.",
        "A_xy": 4.38e-11,
        "A_z": 4.73e-11,
        "delta_paper_nm": {"xy": 28.49, "z": 29.60},
    },
    {
        "set_id": "kvashnin",
        "parameter_set": "Kvashnin et al.",
        "A_xy": 2.95e-11,
        "A_z": 3.02e-11,
        "delta_paper_nm": {"xy": 23.42, "z": 23.70},
    },
    {
        "set_id": "this-work",
        "parameter_set": "This work",
        "A_xy": 3.33e-11,
        "A_z": 3.62e-11,
        "delta_paper_nm": {"xy": 24.88, "z": 25.96},
    },
)


def wall_unit_nm(exchange_A: float, anisotropy_K: float) -> float:
    """Return sqrt(A/K) in nanometres."""
    return math.sqrt(exchange_A / anisotropy_K) * 1.0e9


def analytic_delta_nm(exchange_A: float, anisotropy_K: float) -> float:
    """Return the Bloch wall width pi sqrt(A/K) in nanometres."""
    return math.pi * wall_unit_nm(exchange_A, anisotropy_K)


def analytic_sigma_j_m2(exchange_A: float, anisotropy_K: float) -> float:
    """Return the wall energy per area 4 sqrt(AK) in J/m2."""
    return 4.0 * math.sqrt(exchange_A * anisotropy_K)


def convert_reduced_result(
    reduced: dict[str, Any],
    exchange_A: float,
    anisotropy_K: float,
) -> dict[str, Any]:
    """Scale the N3.1 reduced-unit profile and fitted width to SI units."""
    unit_nm = wall_unit_nm(exchange_A, anisotropy_K)
    delta_nm = math.pi * float(reduced["delta_fit"]) * unit_nm
    analytic_delta = analytic_delta_nm(exchange_A, anisotropy_K)
    sigma_j_m2 = math.sqrt(exchange_A * anisotropy_K) * float(reduced["energy_per_area"])
    analytic_sigma = analytic_sigma_j_m2(exchange_A, anisotropy_K)
    x_nm = [round(float(value) * unit_nm, 8) for value in reduced["x"]]
    return {
        "n_cells": int(reduced["n_cells"]),
        "dt": float(reduced["dt"]),
        "steps": int(reduced["steps"]),
        "alpha": float(reduced["alpha"]),
        "A_J_m": exchange_A,
        "K_J_m3": anisotropy_K,
        "A_1e11": exchange_A * 1.0e11,
        "wall_unit_nm": round(unit_nm, 8),
        "delta_fit_reduced": float(reduced["delta_fit"]),
        "delta_nm": round(delta_nm, 10),
        "delta_analytic_nm": round(analytic_delta, 10),
        "delta_error_nm": round(abs(delta_nm - analytic_delta), 12),
        "energy_j_m2": round(sigma_j_m2, 14),
        "energy_analytic_j_m2": round(analytic_sigma, 14),
        "energy_error_j_m2": round(abs(sigma_j_m2 - analytic_sigma), 18),
        "max_profile_deviation": float(reduced["max_profile_deviation"]),
        "x_nm": x_nm,
        "mz": list(reduced["mz"]),
        "analytic_mz": list(reduced["analytic_mz"]),
    }
