"""Finite open SSH chain used by the first numerical vertical slice.

The hopping pattern matches LoomSciPhys.sshChainHamiltonian:

    sites: 0, 1, 2, ..., 2M+1
    bonds: v, w, v, w, ..., v

At v = 0 the two edge sites are isolated and the M dimers contribute the
single-particle eigenvalues +w and -w.
"""

from __future__ import annotations

import numpy as np


def ssh_chain_hamiltonian(M: int, v: float, w: float) -> np.ndarray:
    """Return the real symmetric single-particle SSH Hamiltonian."""
    if M < 0:
        raise ValueError("M must be non-negative")
    n_sites = 2 * M + 2
    hamiltonian = np.zeros((n_sites, n_sites), dtype=float)
    for i in range(n_sites - 1):
        hopping = v if i % 2 == 0 else w
        hamiltonian[i, i + 1] = hopping
        hamiltonian[i + 1, i] = hopping
    return hamiltonian


def chiral_operator(M: int) -> np.ndarray:
    """Return diag(1, -1, 1, -1, ...) on the 2M+2 sites."""
    n_sites = 2 * M + 2
    return np.diag([1.0 if i % 2 == 0 else -1.0 for i in range(n_sites)])


def expected_v0_spectrum(M: int, w: float) -> list[float]:
    """Analytic v = 0 spectrum, sorted ascending."""
    values = [0.0, 0.0]
    values.extend([w] * M)
    values.extend([-w] * M)
    return sorted(values)


def zero_mode_count(eigenvalues: np.ndarray, tolerance: float = 1e-10) -> int:
    """Count eigenvalues whose magnitude is at most tolerance."""
    return int(np.count_nonzero(np.abs(eigenvalues) <= tolerance))


def max_zero_mode_edge_weight(
    eigenvectors: np.ndarray, eigenvalues: np.ndarray, tolerance: float = 1e-10
) -> float:
    """Largest edge weight among numerically zero eigenvectors.

    The weight is |psi[0]|^2 + |psi[-1]|^2. For the v = 0 zero-mode subspace
    this should be 1 for every vector in the subspace.
    """
    weights: list[float] = []
    for index, eigenvalue in enumerate(eigenvalues):
        if abs(float(eigenvalue)) <= tolerance:
            vector = eigenvectors[:, index]
            weights.append(float(abs(vector[0]) ** 2 + abs(vector[-1]) ** 2))
    return max(weights) if weights else 0.0
