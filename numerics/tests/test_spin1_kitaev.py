from __future__ import annotations

import unittest

from spin1_kitaev.model import count_length, jacobsthal_target, sector_values


class Spin1KitaevTest(unittest.TestCase):
    def test_jacobsthal_formula(self) -> None:
        self.assertEqual(jacobsthal_target(4), 11)
        self.assertEqual(jacobsthal_target(8), 171)

    def test_transfer_matrix_count_small(self) -> None:
        r4 = count_length(4)
        self.assertEqual(r4["total_dimension"], 81)
        self.assertEqual(r4["total_chiral_index"], 11)
        self.assertEqual(r4["max_abs_delta"], 2)
        r8 = count_length(8)
        self.assertEqual(r8["total_dimension"], 6561)
        self.assertEqual(r8["total_chiral_index"], 171)
        self.assertEqual(r8["sector_count"], 256)

    def test_sector_values_integer(self) -> None:
        d, delta = sector_values((1, 1, 1, 1))
        self.assertIsInstance(d, int)
        self.assertIsInstance(delta, int)
        self.assertGreaterEqual(d, 0)


if __name__ == "__main__":
    unittest.main()
