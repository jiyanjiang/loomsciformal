"""Small, checkable SSH chain lab for C1 Part III.

This is a teaching lab. It reuses the single-particle SSH model used by the
numerical evidence layer, but it is not itself a numerical claim and does not
write a run manifest.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from fock_space.car import annihilation, creation
from ssh_chain_ed.model import (
    chiral_operator,
    expected_v0_spectrum,
    max_zero_mode_edge_weight,
    ssh_chain_hamiltonian,
    zero_mode_count,
)


def analyze_single_particle(
    M: int,
    v: float,
    w: float,
    tolerance: float = 1e-10,
) -> dict[str, Any]:
    """Return spectrum, chiral residual, and zero-mode data for one chain."""
    hamiltonian = ssh_chain_hamiltonian(M, v, w)
    gamma = chiral_operator(M)
    eigenvalues, eigenvectors = np.linalg.eigh(hamiltonian)
    eigenvalues = np.sort(eigenvalues)
    chiral_residual = float(np.max(np.abs(gamma @ hamiltonian @ gamma + hamiltonian)))
    zeros = zero_mode_count(eigenvalues, tolerance)
    edge_weight = max_zero_mode_edge_weight(eigenvectors, eigenvalues, tolerance)
    expected = None
    spectrum_error = None
    if abs(v) <= tolerance:
        expected = np.array(expected_v0_spectrum(M, w), dtype=float)
        spectrum_error = float(np.max(np.abs(eigenvalues - expected)))
    return {
        "M": M,
        "n_sites": 2 * M + 2,
        "v": v,
        "w": w,
        "eigenvalues": [round(float(value), 12) for value in eigenvalues],
        "chiral_residual": round(chiral_residual, 12),
        "zero_mode_count": zeros,
        "max_zero_mode_edge_weight": round(float(edge_weight), 12),
        "expected_v0_spectrum": (
            [round(float(value), 12) for value in expected] if expected is not None else None
        ),
        "v0_spectrum_error": round(float(spectrum_error), 12) if spectrum_error is not None else None,
    }


def dimer_fock_block(w: float) -> list[float]:
    """Return the four eigenvalues of the two-mode dimer Fock block.

    The block is H_F = w (c_0^dagger c_1 + c_1^dagger c_0) on the two modes
    of one dimer. Its analytic eigenvalues are 0, w, -w, 0.
    """
    a0 = annihilation(2, 0)
    a1 = annihilation(2, 1)
    c0 = creation(2, 0)
    c1 = creation(2, 1)
    hamiltonian = w * (c0 @ a1 + c1 @ a0)
    hamiltonian = 0.5 * (hamiltonian + hamiltonian.T)
    return [round(float(value), 12) for value in np.linalg.eigvalsh(hamiltonian)]


def main() -> None:
    print("C1 Part III SSH teaching lab (not a numerical claim)")
    case = analyze_single_particle(M=2, v=0.0, w=1.0)
    print(f"M=2, sites={case['n_sites']}, v=0, w=1")
    print("single-particle spectrum:")
    for value in case["eigenvalues"]:
        print(f"  {value: .12f}")
    print(f"chiral residual: {case['chiral_residual']:.3e}")
    print(f"zero-mode count: {case['zero_mode_count']}")
    print(f"max zero-mode edge weight: {case['max_zero_mode_edge_weight']:.12f}")
    print(f"v=0 spectrum error: {case['v0_spectrum_error']:.3e}")
    print("dimer Fock block eigenvalues (w=1):")
    for value in dimer_fock_block(1.0):
        print(f"  {value: .12f}")
    nonzero = analyze_single_particle(M=2, v=0.25, w=1.0)
    print(f"v=0.25 zero-mode count: {nonzero['zero_mode_count']}")


if __name__ == "__main__":
    main()
