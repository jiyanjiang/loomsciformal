"""Spin-1/2 Heisenberg chain and small-size exact diagonalization."""

from __future__ import annotations

import numpy as np

SZ = np.array([[0.5, 0.0], [0.0, -0.5]], dtype=float)
SP = np.array([[0.0, 1.0], [0.0, 0.0]], dtype=float)
SM = np.array([[0.0, 0.0], [1.0, 0.0]], dtype=float)
I2 = np.eye(2, dtype=float)


def op_at(operator: np.ndarray, site: int, n_sites: int) -> np.ndarray:
    """Embed a one-site operator into the full 2^N Hilbert space."""
    result = np.array([[1.0]])
    for index in range(n_sites):
        result = np.kron(result, operator if index == site else I2)
    return result


def heisenberg_hamiltonian(n_sites: int, J: float = 1.0) -> np.ndarray:
    """Open spin-1/2 Heisenberg Hamiltonian H = J sum_i S_i . S_{i+1}."""
    if n_sites < 2:
        raise ValueError("n_sites must be at least 2")
    dimension = 2**n_sites
    hamiltonian = np.zeros((dimension, dimension), dtype=float)
    for site in range(n_sites - 1):
        sz_i = op_at(SZ, site, n_sites)
        sz_j = op_at(SZ, site + 1, n_sites)
        sp_i = op_at(SP, site, n_sites)
        sm_j = op_at(SM, site + 1, n_sites)
        sm_i = op_at(SM, site, n_sites)
        sp_j = op_at(SP, site + 1, n_sites)
        hamiltonian += J * (
            sz_i @ sz_j + 0.5 * (sp_i @ sm_j + sm_i @ sp_j)
        )
    return hamiltonian


def exact_ground_energy(n_sites: int, J: float = 1.0) -> float:
    """Exact ground-state energy from dense diagonalization."""
    eigenvalues = np.linalg.eigvalsh(heisenberg_hamiltonian(n_sites, J))
    return float(eigenvalues[0])
