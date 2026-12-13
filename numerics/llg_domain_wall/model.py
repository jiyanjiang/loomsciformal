"""Reduced-unit 1D micromagnetic domain-wall model.

Energy functional:

    E = integral [ (dm/dx)^2 + (1 - m_z^2) ] dx

in units where the exchange stiffness and anisotropy density are both one.
The analytic 180-degree wall is m_z = tanh(x / Delta) with Delta = 1 and
energy per area sigma = 4. Boundary spins are fixed to -z and +z.
"""

from __future__ import annotations

import numpy as np


def initial_wall(n_cells: int, length: float = 20.0, delta0: float = 1.6) -> tuple[np.ndarray, np.ndarray]:
    x = np.linspace(-length / 2, length / 2, n_cells)
    m = np.zeros((n_cells, 3), dtype=float)
    m[:, 0] = 1.0 / np.cosh(x / delta0)
    m[:, 2] = np.tanh(x / delta0)
    m[0] = [0.0, 0.0, -1.0]
    m[-1] = [0.0, 0.0, 1.0]
    return x, normalize(m)


def normalize(m: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(m, axis=1)[:, None]
    out = m / np.maximum(norm, 1e-15)
    out[0] = [0.0, 0.0, -1.0]
    out[-1] = [0.0, 0.0, 1.0]
    return out


def fit_wall_width(x: np.ndarray, m: np.ndarray) -> tuple[float, float]:
    """Fit m_z = tanh((x-x0)/Delta) in the interior."""
    mask = np.abs(m[:, 2]) < 0.98
    if int(np.count_nonzero(mask)) < 4:
        mask = np.ones_like(m[:, 2], dtype=bool)
    slope, intercept = np.polyfit(np.arctanh(m[mask, 2]), x[mask], 1)
    return abs(float(slope)), float(intercept)


def energy_per_area(x: np.ndarray, m: np.ndarray) -> float:
    dx = float(x[1] - x[0])
    exchange = dx * float(np.sum(((m[1:] - m[:-1]) / dx) ** 2))
    anisotropy = dx * float(np.sum(1.0 - m[:, 2] ** 2))
    return exchange + anisotropy


def analytic_profile(x: np.ndarray) -> np.ndarray:
    return np.tanh(x)
