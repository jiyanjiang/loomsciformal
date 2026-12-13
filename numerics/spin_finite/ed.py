"""Exact diagonalization of the Heisenberg dimer and symmetric triangle.

This is a teaching lab for E1 Part I. It is deliberately not a numerical
claim: no run manifest or library record is produced.
"""

from __future__ import annotations

import numpy as np

from heisenberg_dmrg.model import SM, SP, SZ, heisenberg_hamiltonian, op_at


def spin_dot(site_i: int, site_j: int, n_sites: int, coupling: float = 1.0) -> np.ndarray:
    """Return coupling * S_i . S_j embedded in the full Hilbert space."""
    sz_i = op_at(SZ, site_i, n_sites)
    sz_j = op_at(SZ, site_j, n_sites)
    sp_i = op_at(SP, site_i, n_sites)
    sm_j = op_at(SM, site_j, n_sites)
    sm_i = op_at(SM, site_i, n_sites)
    sp_j = op_at(SP, site_j, n_sites)
    return coupling * (sz_i @ sz_j + 0.5 * (sp_i @ sm_j + sm_i @ sp_j))


def dimer_hamiltonian(coupling: float = 1.0) -> np.ndarray:
    """H = J S_1 . S_2 on two spin-1/2 sites."""
    return heisenberg_hamiltonian(2, coupling)


def triangle_hamiltonian(coupling: float = 1.0) -> np.ndarray:
    """H = J (S_A.S_B + S_B.S_C + S_A.S_C) on three spin-1/2 sites."""
    n_sites = 3
    hamiltonian = np.zeros((2**n_sites, 2**n_sites), dtype=float)
    for i, j in ((0, 1), (1, 2), (0, 2)):
        hamiltonian += spin_dot(i, j, n_sites, coupling)
    return hamiltonian


def spectrum(hamiltonian: np.ndarray) -> list[float]:
    """Sorted eigenvalues of a Hermitian Hamiltonian."""
    return [float(value) for value in np.linalg.eigvalsh(hamiltonian)]


def dimer_spectrum(coupling: float = 1.0) -> list[float]:
    return spectrum(dimer_hamiltonian(coupling))


def triangle_spectrum(coupling: float = 1.0) -> list[float]:
    return spectrum(triangle_hamiltonian(coupling))


def main() -> None:
    dimer = dimer_spectrum()
    triangle = triangle_spectrum()
    print("Dimer spectrum (J = 1):")
    for value in dimer:
        print(f"  {value: .12f}")
    print("singlet-triplet gap:", f"{dimer[1] - dimer[0]:.12f}")
    print("Triangle spectrum (J = 1):")
    for value in triangle:
        print(f"  {value: .12f}")
    print("quartet-doublet gap:", f"{triangle[4] - triangle[3]:.12f}")


if __name__ == "__main__":
    main()
