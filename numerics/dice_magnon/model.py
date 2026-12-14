"""Dice-lattice J-K-Gamma-Gamma' magnon BdG model for arXiv:2612.09703v1.

The implementation follows Eq. (1)-(11) of the paper in the [111]-polarized
phase:
  * three-site unit cell A (rim), B (hub), C (rim);
  * lattice vectors a1, a2 and basis positions rA=(0,0), rB=(0,-a), rC=(0,-2a);
  * dimensionless coefficients Q, tau, p from Eq. (4);
  * six-mode Bogoliubov dynamical matrix D_k = eta H_k from Eq. (6)-(7);
  * Berry curvature Eq. (10) with physical-position velocity V_mu;
  * Chern number Eq. (11), plus an FHS link-variable cross-check.

Units: exchange parameters and hbar are measured in units of E0; momentum is
dimensionless (k in units of 1/a), and a=1 in the position vertex R_mu.
"""

from __future__ import annotations

import cmath
import math
from typing import Any

import numpy as np
from scipy import linalg

ZETA = cmath.exp(2j * cmath.pi / 3.0)
ETA = np.diag([1.0, 1.0, 1.0, -1.0, -1.0, -1.0])
A1 = np.array([math.sqrt(3.0) / 2.0, 1.5], dtype=float)
A2 = np.array([-math.sqrt(3.0) / 2.0, 1.5], dtype=float)
LATTICE_MATRIX = np.array([A1, A2], dtype=float)
LATTICE_INVERSE = np.linalg.inv(LATTICE_MATRIX)
CELL_AREA = float(math.sqrt(3.0) * 1.5)  # |a1 x a2| = 3 sqrt(3) / 2
# R_mu = I2 (x) diag(r_A, r_B, r_C), with r_A=(0,0), r_B=(0,-1), r_C=(0,-2).
R_X = np.zeros((6, 6), dtype=complex)
R_Y = np.diag([0.0, -1.0, -2.0, 0.0, -1.0, -2.0]).astype(complex)


def exchange_coefficients(params: dict[str, float]) -> dict[str, float]:
    """Return E0, Q, tau, p, e and d from Eq. (3)-(4) and the text below Eq. (8)."""
    J = float(params["J"])
    K = float(params["K"])
    Gamma = float(params["Gamma"])
    Gamma_prime = float(params["Gamma_prime"])
    hbar = float(params["hbar"])
    values = [J, K, Gamma, Gamma_prime, hbar]
    if not all(np.isfinite(value) for value in values):
        raise ValueError("exchange parameters and hbar must be finite")
    E0 = float(np.sqrt(J * J + K * K + Gamma * Gamma + Gamma_prime * Gamma_prime))
    if E0 <= 0.0:
        raise ValueError("at least one exchange coupling must be nonzero")
    Q = (3.0 * J + K + 2.0 * Gamma + 4.0 * Gamma_prime) / E0
    tau = (3.0 * J + K - Gamma - 2.0 * Gamma_prime) / (3.0 * E0)
    p = (K + 2.0 * Gamma - 2.0 * Gamma_prime) / (3.0 * E0)
    e = hbar - 2.0 * Q
    d = hbar - Q
    return {
        "E0": E0,
        "Q": Q,
        "tau": tau,
        "p": p,
        "e": e,
        "d": d,
    }


def structure_factors(q1: complex, q2: complex) -> tuple[complex, complex, complex]:
    """Return f_k, g_k, and g_{-k} for q_i = k . a_i."""
    e1 = cmath.exp(1j * q1)
    e2 = cmath.exp(1j * q2)
    f = 1.0 + e1 + e2
    g = 1.0 + np.conj(ZETA) * e1 + ZETA * e2
    g_minus = 1.0 + np.conj(ZETA) * np.conj(e1) + ZETA * np.conj(e2)
    return f, g, g_minus


def _normal_offdiag(f: complex, tau: float) -> np.ndarray:
    return np.array(
        [
            [0.0, tau * f, 0.0],
            [tau * np.conj(f), 0.0, tau * f],
            [0.0, tau * np.conj(f), 0.0],
        ],
        dtype=complex,
    )


def _anomalous_block(g: complex, g_minus: complex, p: float) -> np.ndarray:
    return np.array(
        [
            [0.0, p * g, 0.0],
            [p * g_minus, 0.0, p * g],
            [0.0, p * g_minus, 0.0],
        ],
        dtype=complex,
    )


def _blocks_from_fg(
    f: complex, g: complex, g_minus: complex, coeffs: dict[str, float]
) -> tuple[np.ndarray, np.ndarray]:
    A = np.diag([coeffs["d"], coeffs["e"], coeffs["d"]]).astype(complex) + _normal_offdiag(
        f, coeffs["tau"]
    )
    B = _anomalous_block(g, g_minus, coeffs["p"])
    return A, B


def _full_hamiltonian(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    # A_{-k}^T = A_k and H_k is Hermitian; lower-left is B_k^dagger.
    return np.block([[A, B], [B.conj().T, A]])


def hamiltonian_q(q1: complex, q2: complex, coeffs: dict[str, float]) -> np.ndarray:
    """Return the 6x6 Bogoliubov matrix H_k at (q1,q2)."""
    f, g, g_minus = structure_factors(q1, q2)
    A, B = _blocks_from_fg(f, g, g_minus, coeffs)
    return _full_hamiltonian(A, B)


def hamiltonian_and_derivatives_q(
    q1: complex, q2: complex, coeffs: dict[str, float]
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return H_k, dH/dq1, dH/dq2 analytically."""
    e1 = cmath.exp(1j * q1)
    e2 = cmath.exp(1j * q2)
    e1c = cmath.exp(-1j * q1)
    e2c = cmath.exp(-1j * q2)
    f = 1.0 + e1 + e2
    g = 1.0 + np.conj(ZETA) * e1 + ZETA * e2
    g_minus = 1.0 + np.conj(ZETA) * e1c + ZETA * e2c
    df1 = 1j * e1
    df2 = 1j * e2
    dg1 = 1j * np.conj(ZETA) * e1
    dg2 = 1j * ZETA * e2
    dgm1 = -1j * np.conj(ZETA) * e1c
    dgm2 = -1j * ZETA * e2c

    A, B = _blocks_from_fg(f, g, g_minus, coeffs)
    H = _full_hamiltonian(A, B)

    tau = coeffs["tau"]
    p = coeffs["p"]
    dA1 = _normal_offdiag(df1, tau)
    dB1 = _anomalous_block(dg1, dgm1, p)
    dH1 = _full_hamiltonian(dA1, dB1)
    dA2 = _normal_offdiag(df2, tau)
    dB2 = _anomalous_block(dg2, dgm2, p)
    dH2 = _full_hamiltonian(dA2, dB2)
    return H, dH1, dH2


def hamiltonian_and_derivatives_k(
    kx: float, ky: float, coeffs: dict[str, float]
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return H_k, dH/dk_x, dH/dk_y using q_i = k . a_i."""
    q1 = kx * A1[0] + ky * A1[1]
    q2 = kx * A2[0] + ky * A2[1]
    H, dH_dq1, dH_dq2 = hamiltonian_and_derivatives_q(q1, q2, coeffs)
    dH_dkx = A1[0] * dH_dq1 + A2[0] * dH_dq2
    dH_dky = A1[1] * dH_dq1 + A2[1] * dH_dq2
    return H, dH_dkx, dH_dky


def _paraunitary_modes(
    H: np.ndarray,
) -> tuple[list[tuple[float, int, np.ndarray]], list[tuple[float, int, np.ndarray]]]:
    """Diagonalize D = eta H and return metric-normalized positive/negative modes."""
    eigenvalues, eigenvectors = linalg.eig(ETA @ H)
    positive: list[tuple[float, int, np.ndarray]] = []
    negative: list[tuple[float, int, np.ndarray]] = []
    for index in range(6):
        vector = eigenvectors[:, index]
        norm = complex(np.vdot(vector, ETA @ vector))  # v^dagger eta v
        if abs(norm) < 1e-9:
            raise ValueError("null bosonic normalization encountered")
        sigma = 1 if norm.real > 0.0 else -1
        vector = vector / np.sqrt(abs(norm))
        energy = complex(eigenvalues[index])
        if abs(energy.imag) > 1e-6:
            raise ValueError("complex BdG eigenvalue; system is not in a stable real sector")
        entry = (float(energy.real), sigma, vector)
        if sigma == 1:
            positive.append(entry)
        else:
            negative.append(entry)
    positive.sort(key=lambda item: item[0])
    negative.sort(key=lambda item: item[0])
    if len(positive) != 3 or len(negative) != 3:
        raise ValueError("expected three positive-norm and three negative-norm modes")
    return positive, negative


def _point_curvature_q(
    q1: float, q2: float, coeffs: dict[str, float]
) -> tuple[np.ndarray, np.ndarray]:
    """Return positive-band Berry curvatures and energies at (q1,q2)."""
    H, dH_dq1, dH_dq2 = hamiltonian_and_derivatives_q(q1, q2, coeffs)
    dH_dkx = A1[0] * dH_dq1 + A2[0] * dH_dq2
    dH_dky = A1[1] * dH_dq1 + A2[1] * dH_dq2
    positive, negative = _paraunitary_modes(H)
    modes = positive + negative
    energies = np.array([entry[0] for entry in modes], dtype=float)
    sigmas = np.array([entry[1] for entry in modes], dtype=float)
    vectors = np.array([entry[2] for entry in modes], dtype=complex)  # rows = modes

    V_x = dH_dkx - 1j * (R_X @ H - H @ R_X)
    V_y = dH_dky - 1j * (R_Y @ H - H @ R_Y)
    X = vectors.conj() @ V_x @ vectors.T
    Y = vectors.conj() @ V_y @ vectors.T

    omega = np.zeros(3, dtype=float)
    for n in range(3):
        total = 0.0j
        for m in range(6):
            if m == n:
                continue
            denom = (energies[n] - energies[m]) ** 2
            total += sigmas[m] * X[n, m] * Y[m, n] / denom
        omega[n] = -2.0 * float(np.imag(total))
    pos_energies = energies[:3]
    return omega, pos_energies


def evaluate_mesh(mesh_size: int, params: dict[str, float]) -> dict[str, Any]:
    """Evaluate Chern integrals, band extrema and gaps on an N x N q-mesh."""
    if mesh_size < 4:
        raise ValueError("mesh_size must be at least 4")
    coeffs = exchange_coefficients(params)
    grid = np.arange(mesh_size, dtype=float) * (2.0 * np.pi / mesh_size) - np.pi
    dq = 2.0 * np.pi / mesh_size
    d_area_k = (dq * dq) / CELL_AREA

    chern_integrals = np.zeros(3, dtype=float)
    curvature_max_abs = np.zeros(3, dtype=float)
    band_min = np.full(3, np.inf, dtype=float)
    band_max = np.full(3, -np.inf, dtype=float)
    direct_gap_min = np.full(2, np.inf, dtype=float)

    for q1 in grid:
        for q2 in grid:
            omega, energies = _point_curvature_q(q1, q2, coeffs)
            chern_integrals += omega * d_area_k
            curvature_max_abs = np.maximum(curvature_max_abs, np.abs(omega))
            band_min = np.minimum(band_min, energies)
            band_max = np.maximum(band_max, energies)
            direct_gap_min = np.minimum(
                direct_gap_min, np.array([energies[1] - energies[0], energies[2] - energies[1]])
            )

    chern_integrals /= 2.0 * np.pi
    global_gaps = np.array(
        [
            max(0.0, band_min[1] - band_max[0]),
            max(0.0, band_min[2] - band_max[1]),
        ]
    )
    return {
        "mesh_size": int(mesh_size),
        "chern_integrals": [float(value) for value in chern_integrals],
        "chern_rounded": [int(np.rint(value)) for value in chern_integrals],
        "curvature_max_abs": [float(value) for value in curvature_max_abs],
        "band_min": [float(value) for value in band_min],
        "band_max": [float(value) for value in band_max],
        "middle_band_width": float(band_max[1] - band_min[1]),
        "direct_gaps": [float(value) for value in direct_gap_min],
        "global_gaps": [float(value) for value in global_gaps],
    }


def _link(current: np.ndarray, neighbor: np.ndarray) -> complex:
    """Metric-normalized link variable matching Eq. (10)'s Berry sign."""
    value = complex(np.vdot(neighbor, ETA @ current))
    if abs(value) < 1e-14:
        raise ValueError("zero link overlap; band touch or grid too coarse")
    return value / abs(value)


def fhs_chern_numbers(mesh_size: int, params: dict[str, float]) -> list[float]:
    """Gauge-invariant link-variable Chern numbers with metric-normalized overlaps."""
    if mesh_size < 4:
        raise ValueError("mesh_size must be at least 4")
    coeffs = exchange_coefficients(params)
    grid = np.arange(mesh_size, dtype=float) * (2.0 * np.pi / mesh_size) - np.pi
    vectors = np.zeros((mesh_size, mesh_size, 3, 6), dtype=complex)
    for i, q1 in enumerate(grid):
        for j, q2 in enumerate(grid):
            H = hamiltonian_q(q1, q2, coeffs)
            positive, _negative = _paraunitary_modes(H)
            for n, (_energy, _sigma, vector) in enumerate(positive):
                vectors[i, j, n] = vector

    chern = np.zeros(3, dtype=float)
    for n in range(3):
        phase_sum = 0.0
        for i in range(mesh_size):
            ip = (i + 1) % mesh_size
            for j in range(mesh_size):
                jp = (j + 1) % mesh_size
                v00 = vectors[i, j, n]
                v10 = vectors[ip, j, n]
                v11 = vectors[ip, jp, n]
                v01 = vectors[i, jp, n]
                u1a = _link(v00, v10)
                u2b = _link(v10, v11)
                u1c = _link(v01, v11)
                u2d = _link(v00, v01)
                plaquette = u1a * u2b * np.conj(u1c) * np.conj(u2d)
                phase_sum += float(np.angle(plaquette))
        chern[n] = phase_sum / (2.0 * np.pi)
    return [float(value) for value in chern]
