from __future__ import annotations

import unittest

import numpy as np

from dice_magnon.model import (
    evaluate_mesh,
    exchange_coefficients,
    fhs_chern_numbers,
    hamiltonian_and_derivatives_k,
    hamiltonian_and_derivatives_q,
    hamiltonian_q,
)

PARAMS = {
    "J": 0.0,
    "K": 0.0,
    "Gamma": 0.8570,
    "Gamma_prime": -0.5153,
    "hbar": 8.0,
}


class DiceMagnonTest(unittest.TestCase):
    def test_coefficients_and_hermiticity(self) -> None:
        coeffs = exchange_coefficients(PARAMS)
        self.assertAlmostEqual(coeffs["E0"], 1.0, places=4)
        self.assertAlmostEqual(coeffs["Q"], -0.3472029, places=6)
        self.assertAlmostEqual(coeffs["tau"], 0.0578672, places=6)
        self.assertAlmostEqual(coeffs["p"], 0.9148744, places=6)
        for q1, q2 in ((0.0, 0.0), (0.3, -0.7), (1.2, 2.1)):
            H = hamiltonian_q(q1, q2, coeffs)
            self.assertEqual(H.shape, (6, 6))
            self.assertLess(float(np.max(np.abs(H - H.conj().T))), 1e-14)

    def test_analytic_derivatives_match_finite_difference(self) -> None:
        coeffs = exchange_coefficients(PARAMS)
        eps = 1e-6
        q1, q2 = 0.37, -1.12
        H, d1, d2 = hamiltonian_and_derivatives_q(q1, q2, coeffs)
        Hp = hamiltonian_and_derivatives_q(q1 + eps, q2, coeffs)[0]
        Hm = hamiltonian_and_derivatives_q(q1 - eps, q2, coeffs)[0]
        self.assertLess(float(np.max(np.abs(d1 - (Hp - Hm) / (2.0 * eps)))), 1e-8)
        Hp = hamiltonian_and_derivatives_q(q1, q2 + eps, coeffs)[0]
        Hm = hamiltonian_and_derivatives_q(q1, q2 - eps, coeffs)[0]
        self.assertLess(float(np.max(np.abs(d2 - (Hp - Hm) / (2.0 * eps)))), 1e-8)
        kx, ky = 0.4, 0.25
        H, dx, dy = hamiltonian_and_derivatives_k(kx, ky, coeffs)
        Hp = hamiltonian_and_derivatives_k(kx + eps, ky, coeffs)[0]
        Hm = hamiltonian_and_derivatives_k(kx - eps, ky, coeffs)[0]
        self.assertLess(float(np.max(np.abs(dx - (Hp - Hm) / (2.0 * eps)))), 1e-8)
        Hp = hamiltonian_and_derivatives_k(kx, ky + eps, coeffs)[0]
        Hm = hamiltonian_and_derivatives_k(kx, ky - eps, coeffs)[0]
        self.assertLess(float(np.max(np.abs(dy - (Hp - Hm) / (2.0 * eps)))), 1e-8)

    def test_chern_tuple_and_diagnostics(self) -> None:
        result = evaluate_mesh(24, PARAMS)
        self.assertEqual(result["chern_rounded"], [2, -3, 1])
        max_error = max(
            abs(result["chern_integrals"][index] - [2, -3, 1][index])
            for index in range(3)
        )
        self.assertLess(max_error, 0.06)
        self.assertAlmostEqual(result["chern_integrals"][0] + result["chern_integrals"][1] + result["chern_integrals"][2], 0.0, places=8)
        self.assertGreater(min(result["direct_gaps"]), 0.03)
        self.assertAlmostEqual(result["middle_band_width"], 0.1096, delta=0.005)
        self.assertAlmostEqual(result["global_gaps"][1], 0.0, places=6)
        self.assertAlmostEqual(result["global_gaps"][0], 0.0174, delta=0.003)

    def test_fhs_cross_check(self) -> None:
        chern = fhs_chern_numbers(18, PARAMS)
        for value, target in zip(chern, [2.0, -3.0, 1.0]):
            self.assertAlmostEqual(value, target, places=6)


if __name__ == "__main__":
    unittest.main()
