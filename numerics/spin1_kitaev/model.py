"""Transfer-matrix chiral index for the periodic spin-1 Kitaev chain.

Implements Sec. III A of arXiv:2611.25051 for even periodic chains.

Bond-charge sectors w=(w_1,...,w_L), w_j=+/-1 have transfer matrices
T^(+) and T^(-) on the Cartesian local basis (x,y,z).  The sector dimension is
    D(w) = Tr[T(w_1) ... T(w_L)],
and the signed chiral imbalance is
    Delta(w) = Tr[T(w_1) D T(w_2) T(w_3) D T(w_4) ...],
with D=diag(1,1,-1) applied on the odd bonds; summing |Delta(w)| over all
2^L sectors gives the chiral-index lower bound on exact zero modes.
"""

from __future__ import annotations

import itertools
from typing import Any

Matrix = tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]]

IDENTITY: Matrix = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
T_PLUS: Matrix = ((0, 1, 1), (1, 0, 0), (0, 1, 1))
T_MINUS: Matrix = ((1, 0, 0), (0, 1, 1), (1, 0, 0))
D_CHIRAL: Matrix = ((1, 0, 0), (0, 1, 0), (0, 0, -1))


def matmul(A: Matrix, B: Matrix) -> Matrix:
    return (
        (
            A[0][0] * B[0][0] + A[0][1] * B[1][0] + A[0][2] * B[2][0],
            A[0][0] * B[0][1] + A[0][1] * B[1][1] + A[0][2] * B[2][1],
            A[0][0] * B[0][2] + A[0][1] * B[1][2] + A[0][2] * B[2][2],
        ),
        (
            A[1][0] * B[0][0] + A[1][1] * B[1][0] + A[1][2] * B[2][0],
            A[1][0] * B[0][1] + A[1][1] * B[1][1] + A[1][2] * B[2][1],
            A[1][0] * B[0][2] + A[1][1] * B[1][2] + A[1][2] * B[2][2],
        ),
        (
            A[2][0] * B[0][0] + A[2][1] * B[1][0] + A[2][2] * B[2][0],
            A[2][0] * B[0][1] + A[2][1] * B[1][1] + A[2][2] * B[2][1],
            A[2][0] * B[0][2] + A[2][1] * B[1][2] + A[2][2] * B[2][2],
        ),
    )


def trace(A: Matrix) -> int:
    return A[0][0] + A[1][1] + A[2][2]


def jacobsthal_target(L: int) -> int:
    """Predicted total chiral index J_{L+1} = (2^(L+1)+1)/3 for even L."""
    if L < 2 or L % 2:
        raise ValueError("L must be an even integer >= 2")
    return (2 ** (L + 1) + 1) // 3


def sector_values(bits: tuple[int, ...]) -> tuple[int, int]:
    """Return (sector dimension D(w), signed chiral imbalance Delta(w))."""
    P: Matrix = IDENTITY
    Q: Matrix = IDENTITY
    for index, bit in enumerate(bits):
        T = T_PLUS if bit == 1 else T_MINUS
        P = matmul(P, T)
        Q = matmul(Q, T)
        # D on odd bonds: after bonds 1,3,5,... (0-based even index)
        if index % 2 == 0:
            Q = matmul(Q, D_CHIRAL)
    return trace(P), trace(Q)


def count_length(L: int, collect_sectors: bool = False) -> dict[str, Any]:
    total_dimension = 0
    total_index = 0
    max_abs_delta = 0
    histogram: dict[int, int] = {}
    sectors: list[dict[str, Any]] = []
    for bits in itertools.product((1, -1), repeat=L):
        dimension, delta = sector_values(bits)
        total_dimension += dimension
        abs_delta = abs(delta)
        total_index += abs_delta
        max_abs_delta = max(max_abs_delta, abs_delta)
        histogram[abs_delta] = histogram.get(abs_delta, 0) + 1
        if collect_sectors:
            sectors.append(
                {
                    "w": "".join("+" if bit == 1 else "-" for bit in bits),
                    "dimension": dimension,
                    "delta": delta,
                    "abs_delta": abs_delta,
                }
            )
    return {
        "L": L,
        "sector_count": 2 ** L,
        "total_dimension": total_dimension,
        "expected_dimension": 3 ** L,
        "total_chiral_index": total_index,
        "jacobsthal_target": jacobsthal_target(L),
        "abs_error": abs(total_index - jacobsthal_target(L)),
        "max_abs_delta": max_abs_delta,
        "delta_histogram": {str(key): value for key, value in sorted(histogram.items())},
        "sectors": sectors,
    }
