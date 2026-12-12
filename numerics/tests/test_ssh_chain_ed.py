from __future__ import annotations

import unittest

import numpy as np

from ssh_chain_ed.ed import evaluate_case
from ssh_chain_ed.model import (
    chiral_operator,
    expected_v0_spectrum,
    ssh_chain_hamiltonian,
    zero_mode_count,
)


class SSHChainModelTest(unittest.TestCase):
    def test_hamiltonian_matches_alternating_hopping(self) -> None:
        matrix = ssh_chain_hamiltonian(1, 0.0, 1.0)
        expected = np.array(
            [
                [0.0, 0.0, 0.0, 0.0],
                [0.0, 0.0, 1.0, 0.0],
                [0.0, 1.0, 0.0, 0.0],
                [0.0, 0.0, 0.0, 0.0],
            ]
        )
        np.testing.assert_allclose(matrix, expected, atol=1e-15)

    def test_v0_spectrum_is_analytic(self) -> None:
        case = evaluate_case(2, 0.0, 1.0)
        np.testing.assert_allclose(
            np.array(case["eigenvalues"]),
            np.array(expected_v0_spectrum(2, 1.0)),
            atol=1e-12,
        )
        self.assertEqual(case["zero_mode_count"], 2)
        self.assertAlmostEqual(case["max_zero_mode_edge_weight"], 1.0, places=10)
        self.assertEqual(case["status"], "passed")

    def test_nonzero_v_has_no_zero_mode(self) -> None:
        case = evaluate_case(4, 0.3, 1.0)
        self.assertEqual(case["zero_mode_count"], 0)
        self.assertEqual(case["expected_zero_mode_count"], 0)
        self.assertGreater(case["min_abs_nonzero_eigenvalue"], 0.0)
        values = np.array(case["eigenvalues"])
        np.testing.assert_allclose(values, -values[::-1], atol=1e-10)
        self.assertEqual(case["status"], "passed")

    def test_chiral_operator_is_alternating(self) -> None:
        gamma = chiral_operator(2)
        np.testing.assert_allclose(np.diag(gamma), np.array([1, -1, 1, -1, 1, -1]))

    def test_zero_mode_count_uses_tolerance(self) -> None:
        self.assertEqual(zero_mode_count(np.array([-1.0, 0.0, 1e-12, 1.0])), 2)


if __name__ == "__main__":
    unittest.main()
