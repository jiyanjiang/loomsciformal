from __future__ import annotations

import unittest

import numpy as np

from fock_space.car import (
    annihilation,
    car_residual,
    creation,
    fock_dimension,
    one_particle_subspace,
    ssh_fock_hamiltonian,
)
from ssh_chain_ed.model import ssh_chain_hamiltonian


class FockSpaceTest(unittest.TestCase):
    def test_dimension_and_car(self) -> None:
        self.assertEqual(fock_dimension(4), 16)
        self.assertLess(car_residual(4), 1e-12)

    def test_number_operator(self) -> None:
        a = annihilation(2, 0)
        c = creation(2, 0)
        number = c @ a
        self.assertEqual(int(np.trace(number)), 2)

    def test_ssh_one_particle_sector(self) -> None:
        one_particle = ssh_chain_hamiltonian(1, 1.0, 1.0)
        projected = one_particle_subspace(1, 1.0, 1.0)
        self.assertEqual(projected.shape, one_particle.shape)
        np.testing.assert_allclose(
            np.linalg.eigvalsh(projected),
            np.linalg.eigvalsh(one_particle),
            atol=1e-12,
        )

    def test_fock_hamiltonian_is_hermitian(self) -> None:
        hamiltonian = ssh_fock_hamiltonian(1, 0.3, 1.0)
        np.testing.assert_allclose(hamiltonian, hamiltonian.T, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
