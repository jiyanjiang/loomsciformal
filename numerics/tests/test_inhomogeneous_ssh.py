from __future__ import annotations

import unittest

import numpy as np

from inhomogeneous_ssh.model import (
    evaluate_size,
    exact_zero_mode,
    fit_scaling,
    hamiltonian,
    power_law_couplings,
    zero_mode_extension,
)


class InhomogeneousSSHTest(unittest.TestCase):
    def test_profile_and_zero_mode(self) -> None:
        v, w = power_law_couplings(100, 1.0 / 3.0, 0.25)
        self.assertTrue(np.all(v >= 0))
        self.assertTrue(np.all(w > 0))
        self.assertEqual(float(v[-1]), 0.0)
        psi = exact_zero_mode(100, 1.0 / 3.0, 0.25)
        self.assertEqual(len(psi), 201)
        self.assertAlmostEqual(float(np.linalg.norm(psi)), 1.0, places=12)
        h = hamiltonian(100, 1.0 / 3.0, 0.25)
        self.assertLess(float(np.max(np.abs(h @ psi))), 1e-10)

    def test_extension_and_exponent(self) -> None:
        ext = zero_mode_extension(400, 1.0 / 3.0, 0.25)
        self.assertLess(ext["relative_extension_error"], 0.01)
        fit = fit_scaling([100, 200, 400, 800, 1600], 1.0 / 3.0, 0.25)
        self.assertLess(fit["abs_exponent_error"], 0.05)
        self.assertAlmostEqual(fit["exponent"], 0.5, delta=0.02)

    def test_evaluate_size_residual(self) -> None:
        result = evaluate_size(100, 1.0 / 3.0, 0.25)
        self.assertEqual(result["residual_status"], "passed")
        self.assertEqual(result["norm_status"], "passed")


if __name__ == "__main__":
    unittest.main()
