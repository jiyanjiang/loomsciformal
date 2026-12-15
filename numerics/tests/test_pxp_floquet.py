from __future__ import annotations

import math
import unittest

import numpy as np
from scipy import sparse
from scipy.linalg import expm

from pxp_floquet.model import (
    ChebyshevPropagator,
    build_sector_basis,
    solve_chiral_block_gap,
    theta0_bdi,
)


class PXPFloquetTest(unittest.TestCase):
    def test_small_sector_dimensions_and_hermiticity(self) -> None:
        basis = build_sector_basis(16)
        self.assertEqual(basis.D, 99)
        self.assertEqual(basis.nu0, 9)
        self.assertEqual(basis.H.shape, (99, 99))
        diff = basis.H - basis.H.T
        self.assertLess(float(np.max(np.abs(diff.data))) if diff.nnz else 0.0, 1e-12)

    def test_l32_exact_counts(self) -> None:
        basis = build_sector_basis(32, build_hamiltonian=False)
        self.assertEqual(basis.D, 77436)
        self.assertEqual(basis.nu0, 342)

    def test_chebyshev_propagator_matches_dense_expm(self) -> None:
        basis = build_sector_basis(12)
        tau = 0.7
        h_plus = (basis.H + sparse.diags(basis.z_diag)).tocsr()
        propagator = ChebyshevPropagator(h_plus, tau, coefficient_tol=1e-13)
        rng = np.random.default_rng(0)
        vector = rng.standard_normal(basis.D) + 1j * rng.standard_normal(basis.D)
        vector /= np.linalg.norm(vector)
        expected = expm(-1j * tau * h_plus.toarray()) @ vector
        actual = propagator.apply(vector, dagger=False)
        self.assertLess(float(np.linalg.norm(actual - expected)), 1e-10)
        expected_dagger = expm(1j * tau * h_plus.toarray()) @ vector
        actual_dagger = propagator.apply(vector, dagger=True)
        self.assertLess(float(np.linalg.norm(actual_dagger - expected_dagger)), 1e-10)

    def test_small_floquet_gap_and_bdi_formula(self) -> None:
        basis = build_sector_basis(12)
        omega_d = 0.1
        tau = math.pi / omega_d
        h_plus = basis.H.toarray() + np.diag(basis.z_diag)
        a_plus = expm(-1j * tau * h_plus)
        c = np.diag(basis.chiral_diag)
        u = c @ a_plus.conj().T @ c @ a_plus
        phases = np.abs(np.angle(np.linalg.eigvals(u)))
        phases = np.sort(phases[phases > 1e-6])
        dense_gap = float(phases[0])
        result = solve_chiral_block_gap(basis, lam=1.0, omega_d=omega_d, tolerance=1e-7, maxiter=300)
        self.assertAlmostEqual(result["theta0_data"], dense_gap, places=5)
        self.assertAlmostEqual(theta0_bdi(basis.D, basis.nu0), 2 * math.asin((basis.nu0 - 1) / (basis.D - 1)), places=14)


if __name__ == "__main__":
    unittest.main()
