from __future__ import annotations

import unittest

from llg_domain_wall.llg import relax_domain_wall


class LLGDomainWallTest(unittest.TestCase):
    def test_relaxation_matches_analytic_wall(self) -> None:
        result = relax_domain_wall(64, dt=0.005, steps=4000)
        self.assertLess(abs(result["delta_fit"] - 1.0), 0.02)
        self.assertLess(abs(result["energy_per_area"] - 4.0), 0.02)
        self.assertLess(result["max_profile_deviation"], 0.02)

    def test_time_step_is_stable(self) -> None:
        result = relax_domain_wall(64, dt=0.0025, steps=8000)
        self.assertLess(abs(result["delta_fit"] - 1.0), 0.02)


if __name__ == "__main__":
    unittest.main()
