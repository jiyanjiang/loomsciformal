"""Explicit RK4 integration of the reduced-unit Landau-Lifshitz-Gilbert equation."""

from __future__ import annotations

from typing import Any

import numpy as np

from .model import analytic_profile, energy_per_area, fit_wall_width, initial_wall, normalize


def relax_domain_wall(
    n_cells: int,
    length: float = 20.0,
    delta0: float = 1.6,
    dt: float = 0.005,
    steps: int = 4000,
    alpha: float = 0.5,
) -> dict[str, Any]:
    """Relax a 180-degree wall with exchange + easy-axis anisotropy only.

    This is a reduced-unit 1D LLG pilot. Demagnetization, finite temperature,
    and material-specific SI parameters are intentionally excluded.
    """
    x, m = initial_wall(n_cells, length, delta0)
    dx = float(x[1] - x[0])

    def effective_field(state: np.ndarray) -> np.ndarray:
        field = np.zeros_like(state)
        for component in range(3):
            field[1:-1, component] = (
                2.0
                * (state[2:, component] - 2.0 * state[1:-1, component] + state[:-2, component])
                / dx**2
            )
        field[:, 2] += 2.0 * state[:, 2]
        return field

    def derivative(state: np.ndarray) -> np.ndarray:
        field = effective_field(state)
        precession = np.cross(state, field)
        damping = np.cross(state, precession)
        return -precession - alpha * damping

    for _ in range(steps):
        k1 = derivative(m)
        k2 = derivative(normalize(m + 0.5 * dt * k1))
        k3 = derivative(normalize(m + 0.5 * dt * k2))
        k4 = derivative(normalize(m + dt * k3))
        m = normalize(m + dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0)

    delta_fit, x0 = fit_wall_width(x, m)
    energy = energy_per_area(x, m)
    analytic = analytic_profile(x - x0)
    return {
        "n_cells": n_cells,
        "length": length,
        "delta0": delta0,
        "delta_fit": round(delta_fit, 12),
        "x0": round(x0, 12),
        "energy_per_area": round(energy, 12),
        "delta_error": round(abs(delta_fit - 1.0), 12),
        "energy_error": round(abs(energy - 4.0), 12),
        "max_profile_deviation": round(float(np.max(np.abs(m[:, 2] - analytic))), 12),
        "dt": dt,
        "steps": steps,
        "alpha": alpha,
        "x": [round(float(value), 8) for value in x],
        "mz": [round(float(value), 10) for value in m[:, 2]],
        "analytic_mz": [round(float(value), 10) for value in analytic],
    }
