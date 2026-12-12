from __future__ import annotations

import unittest

from heisenberg_dmrg.dmrg import run_dmrg
from heisenberg_dmrg.model import exact_ground_energy, heisenberg_hamiltonian


class HeisenbergModelTest(unittest.TestCase):
    def test_ed_energy_n6(self) -> None:
        self.assertAlmostEqual(exact_ground_energy(6), -2.4935771338879276, places=10)

    def test_hamiltonian_is_symmetric(self) -> None:
        matrix = heisenberg_hamiltonian(4)
        self.assertEqual(matrix.shape, (16, 16))
        self.assertTrue((matrix == matrix.T).all())

    def test_dmrg_matches_ed_small(self) -> None:
        result = run_dmrg(6, chi_max=16)
        self.assertLess(abs(result["energy"] - exact_ground_energy(6)), 1e-8)
        self.assertLessEqual(result["max_bond_dimension"], 8)
        self.assertGreater(result["max_entanglement_entropy"], 0.0)


if __name__ == "__main__":
    unittest.main()
