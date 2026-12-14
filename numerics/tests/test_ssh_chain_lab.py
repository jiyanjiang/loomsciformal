from __future__ import annotations

import unittest

from ssh_chain_lab.spectrum import analyze_single_particle, dimer_fock_block


class SSHChainLabTest(unittest.TestCase):
    def test_v0_six_site_spectrum_and_zero_modes(self) -> None:
        result = analyze_single_particle(M=2, v=0.0, w=1.0)
        self.assertEqual(result["n_sites"], 6)
        self.assertEqual(result["zero_mode_count"], 2)
        self.assertAlmostEqual(result["chiral_residual"], 0.0, places=10)
        self.assertAlmostEqual(result["max_zero_mode_edge_weight"], 1.0, places=10)
        self.assertAlmostEqual(result["v0_spectrum_error"], 0.0, places=10)
        self.assertEqual(result["eigenvalues"], [-1.0, -1.0, 0.0, 0.0, 1.0, 1.0])

    def test_v_nonzero_removes_zero_modes(self) -> None:
        result = analyze_single_particle(M=2, v=0.25, w=1.0)
        self.assertEqual(result["zero_mode_count"], 0)
        self.assertLess(result["chiral_residual"], 1e-10)

    def test_dimer_fock_block_eigenvalues(self) -> None:
        self.assertEqual(dimer_fock_block(1.5), [-1.5, 0.0, 0.0, 1.5])


if __name__ == "__main__":
    unittest.main()
