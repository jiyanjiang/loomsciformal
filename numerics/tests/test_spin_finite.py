from __future__ import annotations

import unittest

from spin_finite.ed import dimer_spectrum, triangle_spectrum


class SpinFiniteTest(unittest.TestCase):
    def test_dimer_spectrum(self) -> None:
        values = dimer_spectrum()
        self.assertAlmostEqual(values[0], -0.75, places=12)
        for value in values[1:]:
            self.assertAlmostEqual(value, 0.25, places=12)
        self.assertAlmostEqual(values[1] - values[0], 1.0, places=12)

    def test_triangle_spectrum(self) -> None:
        values = triangle_spectrum()
        for value in values[:4]:
            self.assertAlmostEqual(value, -0.75, places=12)
        for value in values[4:]:
            self.assertAlmostEqual(value, 0.75, places=12)
        self.assertAlmostEqual(values[4] - values[3], 1.5, places=12)


if __name__ == "__main__":
    unittest.main()
