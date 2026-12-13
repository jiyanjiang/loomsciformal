from __future__ import annotations

import unittest

from co_domain_wall.llg import relax_co_wall
from co_domain_wall.model import MATERIAL_SETS, analytic_delta_nm, analytic_sigma_j_m2


class CoDomainWallTest(unittest.TestCase):
    def test_table_ii_analytic_widths(self) -> None:
        for material in MATERIAL_SETS:
            for direction in ("xy", "z"):
                computed = analytic_delta_nm(material[f"A_{direction}"], 0.53e6)
                paper = material["delta_paper_nm"][direction]
                self.assertLess(abs(computed - paper) / paper, 0.005)

    def test_relaxation_recovers_si_width(self) -> None:
        exchange_A = 4.38e-11
        result = relax_co_wall(64, exchange_A, 0.53e6, dt=0.0025, steps=8000)
        paper = 28.49
        self.assertLess(abs(result["delta_nm"] - paper) / paper, 0.02)
        self.assertLess(result["max_profile_deviation"], 0.02)

    def test_wall_energy_scaling(self) -> None:
        exchange_A = 4.38e-11
        anisotropy_K = 0.53e6
        result = relax_co_wall(128, exchange_A, anisotropy_K, dt=0.0025, steps=8000)
        analytic = analytic_sigma_j_m2(exchange_A, anisotropy_K)
        self.assertLess(abs(result["energy_j_m2"] - analytic) / analytic, 0.02)


if __name__ == "__main__":
    unittest.main()
