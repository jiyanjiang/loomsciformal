"""SI-scaled wrapper around the N3.1 explicit RK4 LLG kernel."""

from __future__ import annotations

from typing import Any

from llg_domain_wall.llg import relax_domain_wall

from .model import convert_reduced_result


def relax_co_wall(
    n_cells: int,
    exchange_A: float,
    anisotropy_K: float,
    dt: float = 0.0025,
    steps: int = 8000,
    alpha: float = 0.5,
    length: float = 20.0,
    delta0: float = 1.6,
) -> dict[str, Any]:
    """Relax a 180-degree wall and return SI-scaled width and profile.

    The dynamics is the same reduced-unit LLG kernel used in N3.1.  Only the
    length unit sqrt(A/K) and the energy unit sqrt(AK) are material-specific.
    """
    reduced = relax_domain_wall(
        n_cells=n_cells,
        length=length,
        delta0=delta0,
        dt=dt,
        steps=steps,
        alpha=alpha,
    )
    return convert_reduced_result(reduced, exchange_A, anisotropy_K)
