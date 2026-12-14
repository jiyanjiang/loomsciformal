"""Occupation basis, CAR operators, and the SSH Fock Hamiltonian.

This is a teaching lab for C1 Part II. It is not a numerical claim and does not
produce a run manifest.
"""

from __future__ import annotations

import numpy as np

from ssh_chain_ed.model import ssh_chain_hamiltonian


def fock_dimension(n_modes: int) -> int:
    if n_modes < 0:
        raise ValueError("n_modes must be non-negative")
    return 1 << n_modes


def annihilation(n_modes: int, mode: int) -> np.ndarray:
    """Annihilation operator on the occupation basis |n_0 ... n_{N-1}>."""
    if not 0 <= mode < n_modes:
        raise ValueError("mode out of range")
    dimension = fock_dimension(n_modes)
    matrix = np.zeros((dimension, dimension), dtype=float)
    for state in range(dimension):
        if (state >> mode) & 1:
            sign = -1.0 if (state & ((1 << mode) - 1)).bit_count() % 2 else 1.0
            matrix[state ^ (1 << mode), state] = sign
    return matrix


def creation(n_modes: int, mode: int) -> np.ndarray:
    return annihilation(n_modes, mode).T


def number_operator(n_modes: int, mode: int) -> np.ndarray:
    return creation(n_modes, mode) @ annihilation(n_modes, mode)


def car_residual(n_modes: int) -> float:
    """Max residual of the canonical anticommutation relations."""
    identity = np.eye(fock_dimension(n_modes))
    zero = np.zeros_like(identity)
    worst = 0.0
    for i in range(n_modes):
        ai = annihilation(n_modes, i)
        ci = creation(n_modes, i)
        for j in range(n_modes):
            aj = annihilation(n_modes, j)
            cj = creation(n_modes, j)
            expected = identity if i == j else zero
            worst = max(
                worst,
                float(np.max(np.abs(ai @ cj + cj @ ai - expected))),
            )
            worst = max(
                worst,
                float(np.max(np.abs(ai @ aj + aj @ ai))),
            )
    return worst


def ssh_fock_hamiltonian(M: int, v: float, w: float) -> np.ndarray:
    """Lift the one-particle SSH Hamiltonian to the Fock space."""
    one_particle = ssh_chain_hamiltonian(M, v, w)
    n_modes = one_particle.shape[0]
    dimension = fock_dimension(n_modes)
    hamiltonian = np.zeros((dimension, dimension), dtype=float)
    for i in range(n_modes):
        for j in range(n_modes):
            coefficient = float(one_particle[i, j])
            if abs(coefficient) > 0.0:
                hamiltonian += coefficient * (
                    creation(n_modes, i) @ annihilation(n_modes, j)
                )
    return 0.5 * (hamiltonian + hamiltonian.T)


def one_particle_subspace(M: int, v: float, w: float) -> np.ndarray:
    n_modes = 2 * M + 2
    hamiltonian = ssh_fock_hamiltonian(M, v, w)
    indices = [1 << i for i in range(n_modes)]
    return hamiltonian[np.ix_(indices, indices)]


def main() -> None:
    n_modes = 4
    print(f"Fock dimension (N={n_modes}): {fock_dimension(n_modes)}")
    print(f"CAR residual: {car_residual(n_modes):.3e}")
    one_particle = ssh_chain_hamiltonian(1, 1.0, 1.0)
    print("One-particle SSH spectrum:")
    for value in np.linalg.eigvalsh(one_particle):
        print(f"  {value: .12f}")
    print("Fock one-particle-sector spectrum:")
    for value in np.linalg.eigvalsh(one_particle_subspace(1, 1.0, 1.0)):
        print(f"  {value: .12f}")


if __name__ == "__main__":
    main()
