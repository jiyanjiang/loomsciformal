"""Finite-system DMRG for the open spin-1/2 Heisenberg chain."""

from __future__ import annotations

import warnings
from typing import Any

from tenpy.algorithms import dmrg as tenpy_dmrg
from tenpy.models.spins import SpinChain
from tenpy.networks.mps import MPS


def run_dmrg(
    n_sites: int,
    J: float = 1.0,
    chi_max: int = 16,
    max_sweeps: int = 20,
) -> dict[str, Any]:
    """Run a finite DMRG calculation and return a compact evidence record."""
    if n_sites < 2:
        raise ValueError("n_sites must be at least 2")
    if n_sites % 2 != 0:
        raise ValueError("the pilot uses an even number of sites")
    if chi_max < 2:
        raise ValueError("chi_max must be at least 2")

    model = SpinChain(
        dict(
            L=n_sites,
            S=0.5,
            Jx=J,
            Jy=J,
            Jz=J,
            bc_MPS="finite",
            conserve="Sz",
        )
    )
    product_state = ["up", "down"] * (n_sites // 2)
    psi = MPS.from_product_state(
        model.lat.mps_sites(),
        product_state,
        bc="finite",
        unit_cell_width=n_sites,
    )
    initial_chi = min(8, chi_max)
    options = {
        "mixer": True,
        "max_E_err": 1e-10,
        "max_S_err": 1e-8,
        "max_sweeps": max_sweeps,
        "chi_list": {0: initial_chi, 2: chi_max},
    }
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message=".*unit_cell_width.*")
        warnings.filterwarnings("ignore", message=".*unused option.*")
        info = tenpy_dmrg.run(psi, model, options)

    entropy = [float(value) for value in psi.entanglement_entropy()]
    sweep_stats = info.get("sweep_statistics", {})
    truncation = sweep_stats.get("max_trunc_err", [])
    return {
        "n_sites": n_sites,
        "J": J,
        "chi_max": chi_max,
        "energy": float(info["E"]),
        "max_bond_dimension": int(max(psi.chi)),
        "bond_dimensions": [int(value) for value in psi.chi],
        "entanglement_entropy": [round(value, 12) for value in entropy],
        "max_entanglement_entropy": round(max(entropy), 12),
        "max_truncation_error": float(truncation[-1]) if truncation else 0.0,
        "sweeps": len(sweep_stats.get("sweep", [])),
    }
