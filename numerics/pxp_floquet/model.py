"""Toy-model reproduction for arXiv:2611.37172v2 (driven PXP chain).

The bounded R3a target is the symmetry sector k1=0, I=+1 of the periodic
PXP chain with L=32:
  * constrained Hilbert space with no adjacent spin-up excitations;
  * exact symmetry-sector dimension D and chiral imbalance nu0=Tr(C_s);
  * H(lam) = sum_j P_{j-1} sigma_j^x P_{j+1} + lam sum_j sigma_j^z;
  * Floquet U(T,0) = exp(-i tau H(-lam)) exp(-i tau H(lam)), tau = pi/omega_D;
  * smallest positive quasienergy gap theta0^data of U, extracted from the
    larger eigenvalues of the chiral block F = P_- (U + U^dagger)/2 P_-.

The sector basis uses translation orbits at k1=0 and inversion parity I=+1.
The sparse sector Hamiltonian is built exactly from orbit-edge multiplicities.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any

import numpy as np
from scipy import sparse
from scipy.special import jv
from scipy.sparse.linalg import LinearOperator, eigsh


def _path_independent_sets(n: int) -> np.ndarray:
    """Return all independent-set bitmasks on a path of n sites."""
    end0 = np.array([0], dtype=np.uint64)
    end1 = np.array([], dtype=np.uint64)
    for site in range(n):
        new0 = np.concatenate([end0, end1])
        new1 = end0 | np.uint64(1 << site)
        end0, end1 = new0, new1
    return np.concatenate([end0, end1])


def _cycle_independent_sets(L: int) -> np.ndarray:
    """Return all independent-set bitmasks on a cycle of even length L >= 4."""
    if L < 4 or L % 2:
        raise ValueError("L must be an even integer >= 4")
    first_zero = _path_independent_sets(L - 1) << np.uint64(1)
    first_one = (_path_independent_sets(L - 3) << np.uint64(2)) | np.uint64(1)
    return np.concatenate([first_zero, first_one])


def _rotate_left(values: np.ndarray, shift: int, L: int, limit: np.uint64) -> np.ndarray:
    return ((values << np.uint64(shift)) | (values >> np.uint64(L - shift))) & limit


def _min_rotation(values: np.ndarray, L: int) -> np.ndarray:
    limit = np.uint64((1 << L) - 1)
    result = values.copy()
    for shift in range(1, L):
        np.minimum(result, _rotate_left(values, shift, L, limit), out=result)
    return result


@dataclass
class SectorBasis:
    L: int
    D: int
    nu0: int
    canonical: np.ndarray
    orbit_size: np.ndarray
    inv_index: np.ndarray
    is_self_inversion: np.ndarray
    basis_index: np.ndarray
    basis_coeff: np.ndarray
    sign: np.ndarray
    popcount: np.ndarray
    H: sparse.csr_matrix
    z_diag: np.ndarray
    chiral_diag: np.ndarray


def build_sector_basis(L: int, build_hamiltonian: bool = True) -> SectorBasis:
    """Construct the k1=0, I=+1 sector basis and sparse PXP Hamiltonian."""
    if L < 4 or L % 2:
        raise ValueError("L must be an even integer >= 4")
    masks = _cycle_independent_sets(L)
    minimum = _min_rotation(masks, L)
    canonical = np.sort(masks[masks == minimum])
    n_orbits = len(canonical)
    limit = np.uint64((1 << L) - 1)

    period = np.zeros(n_orbits, dtype=np.int32)
    for shift in range(1, L):
        fixed = _rotate_left(canonical, shift, L, limit) == canonical
        select = fixed & (period == 0)
        period[select] = shift
    period[period == 0] = L
    orbit_size = period.astype(np.int32)

    inversion = np.zeros_like(canonical)
    for site in range(L):
        inversion |= (
            (canonical >> np.uint64(site)) & np.uint64(1)
        ) << np.uint64(L - 1 - site)
    inv_min = _min_rotation(inversion, L)
    inv_index = np.searchsorted(canonical, inv_min).astype(np.int32)
    if not np.all(canonical[inv_index] == inv_min):
        raise RuntimeError("inversion orbit not found")
    is_self = inv_index == np.arange(n_orbits, dtype=np.int32)

    basis_index = -np.ones(n_orbits, dtype=np.int32)
    basis_coeff = np.zeros(n_orbits, dtype=np.float64)
    next_index = 0
    for orbit in range(n_orbits):
        if is_self[orbit]:
            basis_index[orbit] = next_index
            basis_coeff[orbit] = 1.0
            next_index += 1
        elif orbit < inv_index[orbit]:
            other = int(inv_index[orbit])
            basis_index[orbit] = next_index
            basis_index[other] = next_index
            basis_coeff[orbit] = 1.0 / math.sqrt(2.0)
            basis_coeff[other] = 1.0 / math.sqrt(2.0)
            next_index += 1
    D = next_index

    popcount = np.array([int(value).bit_count() for value in canonical], dtype=np.int16)
    # Bit 1 is spin up; C_s = prod sigma^z = (-1)^(number of down spins).
    # L is even, so (-1)^(L-popcount) = (-1)^popcount.
    orbit_sign = np.where(popcount % 2 == 0, 1.0, -1.0)
    basis_sign = np.zeros(D, dtype=np.float64)
    for orbit in range(n_orbits):
        if is_self[orbit] or orbit < inv_index[orbit]:
            basis_sign[basis_index[orbit]] = orbit_sign[orbit]
    nu0 = int(np.rint(np.sum(basis_sign)))

    z_diag = np.zeros(D, dtype=np.float64)
    for orbit in range(n_orbits):
        if is_self[orbit] or orbit < inv_index[orbit]:
            # sigma^z = +1 on spin-up (bit 1), -1 on spin-down (bit 0).
            z_diag[basis_index[orbit]] = float(2 * int(popcount[orbit]) - L)

    if build_hamiltonian:
        H = _build_hamiltonian(L, canonical, orbit_size, basis_index, basis_coeff, D)
    else:
        H = sparse.csr_matrix((D, D), dtype=np.float64)
    return SectorBasis(
        L=L,
        D=D,
        nu0=nu0,
        canonical=canonical,
        orbit_size=orbit_size,
        inv_index=inv_index,
        is_self_inversion=is_self,
        basis_index=basis_index,
        basis_coeff=basis_coeff,
        sign=basis_sign,
        popcount=popcount,
        H=H,
        z_diag=z_diag,
        chiral_diag=basis_sign.copy(),
    )


def _build_hamiltonian(
    L: int,
    canonical: np.ndarray,
    orbit_size: np.ndarray,
    basis_index: np.ndarray,
    basis_coeff: np.ndarray,
    D: int,
) -> sparse.csr_matrix:
    n_orbits = len(canonical)
    sizes = orbit_size.astype(np.float64)
    rows: list[np.ndarray] = []
    cols: list[np.ndarray] = []
    data: list[np.ndarray] = []
    for site in range(L):
        left = (site - 1) % L
        right = (site + 1) % L
        neighbor_mask = np.uint64((1 << left) | (1 << right))
        allowed = (canonical & neighbor_mask) == 0
        source_orbits = np.nonzero(allowed)[0]
        if len(source_orbits) == 0:
            continue
        flipped = canonical[source_orbits] ^ np.uint64(1 << site)
        target_reps = _min_rotation(flipped, L)
        target_orbits = np.searchsorted(canonical, target_reps).astype(np.int32)
        if not np.all(canonical[target_orbits] == target_reps):
            raise RuntimeError("flipped state orbit not found")
        weight = (
            np.sqrt(sizes[source_orbits] / sizes[target_orbits])
            * basis_coeff[source_orbits]
            * basis_coeff[target_orbits]
        )
        rows.append(basis_index[target_orbits])
        cols.append(basis_index[source_orbits])
        data.append(weight)
    hamiltonian = sparse.coo_matrix(
        (np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
        shape=(D, D),
    ).tocsr()
    hamiltonian.sum_duplicates()
    return hamiltonian


def theta0_bdi(D: int, nu0: int) -> float:
    """Circular BDI saddle-point gap theta0 = 2 arcsin((|nu0|-1)/(D-1))."""
    if D <= 1:
        raise ValueError("D must exceed 1")
    ratio = (abs(int(nu0)) - 1) / (int(D) - 1)
    if abs(ratio) > 1.0:
        raise ValueError("invalid chiral imbalance for BDI gap formula")
    return float(2.0 * math.asin(ratio))


class ChebyshevPropagator:
    """Sparse Chebyshev approximation of exp(-/+ i tau H)."""

    def __init__(
        self,
        hamiltonian: sparse.csr_matrix,
        tau: float,
        coefficient_tol: float = 1e-11,
        margin_fraction: float = 0.001,
    ) -> None:
        self.H = hamiltonian.tocsr()
        self.tau = float(tau)
        D = self.H.shape[0]
        v0 = np.ones(D, dtype=np.float64) / math.sqrt(D)
        largest = float(
            eigsh(
                self.H,
                k=1,
                which="LA",
                v0=v0,
                tol=1e-5,
                maxiter=500,
                return_eigenvectors=False,
            )[0]
        )
        smallest = float(
            eigsh(
                self.H,
                k=1,
                which="SA",
                v0=v0,
                tol=1e-5,
                maxiter=500,
                return_eigenvectors=False,
            )[0]
        )
        span = largest - smallest
        self.emin = smallest - margin_fraction * span
        self.emax = largest + margin_fraction * span
        self.center = (self.emax + self.emin) / 2.0
        self.half_width = (self.emax - self.emin) / 2.0
        x = self.tau * self.half_width
        mmax_estimate = int(x + 20.0 * x ** (1.0 / 3.0)) + 200
        orders = np.arange(mmax_estimate + 1)
        coefficients = jv(orders, x)
        nonzero = np.nonzero(np.abs(coefficients) > coefficient_tol)[0]
        if len(nonzero) == 0:
            raise RuntimeError("Chebyshev expansion has no nonzero coefficients")
        self.mmax = int(nonzero[-1])
        self.coefficients = coefficients[: self.mmax + 1]
        m = np.arange(self.mmax + 1)
        self.factors_minus = 2.0 * ((-1j) ** m) * self.coefficients
        self.factors_minus[0] = self.coefficients[0]
        self.factors_plus = 2.0 * ((1j) ** m) * self.coefficients
        self.factors_plus[0] = self.coefficients[0]
        self.phase_minus = np.exp(-1j * self.tau * self.center)
        self.phase_plus = np.exp(1j * self.tau * self.center)
        self.x = x

    def apply(self, vector: np.ndarray, dagger: bool = False) -> np.ndarray:
        """Apply exp(-i tau H) or its adjoint exp(+i tau H)."""
        factors = self.factors_plus if dagger else self.factors_minus

        def apply_scaled_H(v: np.ndarray) -> np.ndarray:
            return (self.H @ v - self.center * v) / self.half_width

        t0 = vector.copy()
        result = factors[0] * t0
        if self.mmax >= 1:
            t1 = apply_scaled_H(vector)
            result = result + factors[1] * t1
            for order in range(2, self.mmax + 1):
                t2 = 2.0 * apply_scaled_H(t1) - t0
                result = result + factors[order] * t2
                t0, t1 = t1, t2
        return result * (self.phase_plus if dagger else self.phase_minus)


def solve_chiral_block_gap(
    basis: SectorBasis,
    lam: float,
    omega_d: float,
    seed: int = 42,
    tolerance: float = 1e-4,
    ncv: int = 40,
    maxiter: int = 600,
) -> dict[str, Any]:
    """Find the smallest positive quasienergy gap via the chiral block F."""
    if omega_d <= 0.0:
        raise ValueError("omega_d must be positive")
    tau = math.pi / omega_d
    h_plus = (basis.H + sparse.diags(lam * basis.z_diag)).tocsr()
    propagator = ChebyshevPropagator(h_plus, tau)
    minus = np.where(basis.chiral_diag < 0.0)[0]
    q = len(minus)
    D = basis.D
    count = {"matvec": 0}

    def apply_f(vector: np.ndarray) -> np.ndarray:
        count["matvec"] += 1
        full = np.zeros(D, dtype=complex)
        full[minus] = vector
        w = propagator.apply(full, dagger=False)
        w = basis.chiral_diag * w
        w = propagator.apply(w, dagger=True)
        return -w[minus]

    operator = LinearOperator((q, q), matvec=apply_f, dtype=complex)
    rng = np.random.default_rng(seed)
    v0 = rng.standard_normal(q) + 1j * rng.standard_normal(q)
    v0 = v0 / np.linalg.norm(v0)
    values, vectors = eigsh(
        operator,
        k=1,
        which="LA",
        v0=v0,
        tol=tolerance,
        maxiter=maxiter,
        ncv=ncv,
    )
    top_eigenvalue = float(np.real(values[0]))
    eigenvector = vectors[:, 0]
    residual_vector = apply_f(eigenvector) - top_eigenvalue * eigenvector
    residual = float(np.linalg.norm(residual_vector))
    top_eigenvalue = float(np.clip(top_eigenvalue, -1.0, 1.0))
    theta_data = float(math.acos(top_eigenvalue))
    return {
        "top_eigenvalue": top_eigenvalue,
        "theta0_data": theta_data,
        "eigenvector_residual": residual,
        "matvec_count": int(count["matvec"]),
        "solver": {
            "method": "matrix_free_chiral_block_lanczos",
            "solver": "scipy.sparse.linalg.eigsh",
            "which": "LA",
            "k": 1,
            "ncv": int(ncv),
            "maxiter": int(maxiter),
            "tolerance": float(tolerance),
            "seed": int(seed),
            "chiral_block_dimension": int(q),
        },
        "chebyshev": {
            "degree": int(propagator.mmax),
            "emin": float(propagator.emin),
            "emax": float(propagator.emax),
            "x": float(propagator.x),
        },
    }
