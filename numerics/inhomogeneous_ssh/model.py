"""Inhomogeneous open SSH chain zero mode for R1b (arXiv:2608.11021v2).

The chain has N unit cells and 2N+1 sites:
    A_1, B_1, A_2, B_2, ..., A_N, B_N, A_{N+1}.
Couplings are v_n on (A_n, B_n) and w_n on (B_n, A_{n+1}), n=1..N.
The last A_{N+1} site has no outgoing v bond.

Power-law profile, Eq. (13a) of the paper:
    v_n = (p * (1 - n/N))**alpha
    w_n = ((1 - p) * (n/N))**alpha
with n=1,...,N.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from scipy import sparse


def power_law_couplings(N: int, p: float, alpha: float) -> tuple[np.ndarray, np.ndarray]:
    if N < 1:
        raise ValueError("N must be >= 1")
    if not 0.0 < p < 1.0:
        raise ValueError("p must lie in (0, 1)")
    if alpha <= 0.0:
        raise ValueError("alpha must be positive")
    n = np.arange(1, N + 1, dtype=float)
    v = (p * (1.0 - n / N)) ** alpha
    w = ((1.0 - p) * (n / N)) ** alpha
    return v.astype(float), w.astype(float)


def hamiltonian(N: int, p: float, alpha: float) -> sparse.csr_matrix:
    """Return the (2N+1) x (2N+1) real symmetric single-particle Hamiltonian."""
    v, w = power_law_couplings(N, p, alpha)
    size = 2 * N + 1
    rows: list[int] = []
    cols: list[int] = []
    data: list[float] = []
    for n in range(N):
        a = 2 * n
        b = 2 * n + 1
        rows += [a, b]
        cols += [b, a]
        data += [float(v[n]), float(v[n])]
        c = 2 * n + 2
        rows += [b, c]
        cols += [c, b]
        data += [float(w[n]), float(w[n])]
    return sparse.csr_matrix((data, (rows, cols)), shape=(size, size), dtype=float)


def exact_zero_mode(N: int, p: float, alpha: float) -> np.ndarray:
    """Return the normalized exact lattice zero mode Eq. (A4), length 2N+1."""
    v, w = power_law_couplings(N, p, alpha)
    amp_a = np.empty(N + 1, dtype=float)
    amp_a[0] = 1.0
    for n in range(N):
        amp_a[n + 1] = amp_a[n] * (-v[n] / w[n])
    norm = float(np.linalg.norm(amp_a))
    if norm == 0.0 or not np.isfinite(norm):
        raise RuntimeError("zero mode normalization failed")
    amp_a /= norm
    psi = np.zeros(2 * N + 1, dtype=float)
    psi[0::2] = amp_a
    return psi


def zero_mode_extension(N: int, p: float, alpha: float) -> dict[str, float]:
    """Measure Gaussian spatial extension in unit cells.

    For the paper's Gaussian envelope, |psi|^2 has variance xi^2/2, so
    xi_rms = sqrt(2 Var(n)).
    """
    v, w = power_law_couplings(N, p, alpha)
    psi = exact_zero_mode(N, p, alpha)
    amp_a = psi[0::2]
    probs = amp_a ** 2
    n = np.arange(1, N + 2, dtype=float)
    mean = float(np.sum(n * probs))
    var = float(np.sum((n - mean) ** 2 * probs))
    xi_rms = float(np.sqrt(2.0 * var))
    xi_formula = float(np.sqrt(p * (1.0 - p) * N / alpha))
    return {
        "N": int(N),
        "n_sites": int(2 * N + 1),
        "mean_position": mean,
        "mean_over_N": mean / N,
        "xi_rms": xi_rms,
        "xi_formula": xi_formula,
        "relative_extension_error": abs(xi_rms - xi_formula) / xi_formula,
    }


def evaluate_size(
    N: int,
    p: float,
    alpha: float,
    residual_tolerance: float = 1e-10,
) -> dict[str, Any]:
    h = hamiltonian(N, p, alpha)
    psi = exact_zero_mode(N, p, alpha)
    residual = float(np.max(np.abs(h @ psi)))
    # Parity of chiral operator: A sites even, B sites odd.
    chiral = np.array([1.0 if i % 2 == 0 else -1.0 for i in range(2 * N + 1)])
    chiral_residual = float(np.max(np.abs(chiral[None, :] * h.toarray() * chiral[None, :] + h.toarray()))) if N <= 50 else None
    ext = zero_mode_extension(N, p, alpha)
    ext.update({
        "zero_mode_residual": residual,
        "chiral_residual": chiral_residual,
        "zero_mode_norm": float(np.linalg.norm(psi)),
        "residual_status": "passed" if residual <= residual_tolerance else "failed",
        "norm_status": "passed" if abs(float(np.linalg.norm(psi)) - 1.0) <= 1e-10 else "failed",
    })
    return ext


def fit_scaling(sizes: list[int], p: float, alpha: float) -> dict[str, Any]:
    xs = np.array(sizes, dtype=float)
    ys = np.array([zero_mode_extension(int(N), p, alpha)["xi_rms"] for N in sizes], dtype=float)
    slope, intercept = np.polyfit(np.log(xs), np.log(ys), 1)
    # R^2 in log-log space
    pred = slope * np.log(xs) + intercept
    ss_res = float(np.sum((np.log(ys) - pred) ** 2))
    ss_tot = float(np.sum((np.log(ys) - np.mean(np.log(ys))) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot else 1.0
    return {
        "sizes": [int(N) for N in sizes],
        "exponent": float(slope),
        "prefactor": float(np.exp(intercept)),
        "r_squared_loglog": float(r2),
        "target_exponent": 0.5,
        "abs_exponent_error": abs(float(slope) - 0.5),
    }
