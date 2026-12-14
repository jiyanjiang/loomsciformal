## Reproduction brief

**Core claim.** In linear spin-wave theory for the [111]-polarized dice-lattice
J-K-Gamma-Gamma-prime magnet, the three isolated positive-energy magnon bands at
the sector IV representative point J=0, (K,Gamma,Gamma_prime)/E0 =
(0,0.8570,-0.5153), hbar=8 have ordered Chern numbers (C1,C2,C3)=(2,-3,1),
with zero sum.

**Why it matters.** This is a compact high-Chern magnon target: a 6x6 bosonic
BdG matrix plus Brillouin-zone Berry-curvature integration checks paraunitary
normalization, position vertices, structure factors, and Chern sign conventions.

**Main evidence.** arXiv:2612.09703 Eq. (6)-(7), Eq. (10)-(11), Fig. 5 and
Sec. III C give the target tuple and the direct/global gap diagnostics.

**What was reproduced.** `numerics/dice_magnon/` constructs the three-sublattice
dice-lattice six-mode BdG matrix, uses analytic velocity vertices
`V_mu = dH/dk_mu - i[R_mu,H]`, integrates Eq. (10) on periodic momentum meshes,
and cross-checks with gauge-invariant FHS link variables using
metric-normalized overlaps. At N=48 the raw integrals are
(2.000046084, -3.000082861, 1.000036778) with max error 8.29e-5; the FHS N=24
cross-check gives (2,-3,1) to floating-point precision. Direct gaps
(0.04201, 0.03517), global gaps (0.01746, 0), and middle-band width 0.10954
match the paper's approximate diagnostics.

**Reliability.** The tuple is stable under mesh refinement and independent FHS
cross-check; Hermiticity residual is zero. This remains a finite-grid
equation/value reproduction, not a formal proof or physical confirmation.

**Library decision.** K0 readiness gate moved from `defer_for_base` to
`footnote` after creating the standard cards `bosonic-bdg`,
`berry-curvature-chern-number`, and `magnon-topological-bands`. The result is
recorded as a bounded specialist footnote; `evidence_status` remains `open`.
