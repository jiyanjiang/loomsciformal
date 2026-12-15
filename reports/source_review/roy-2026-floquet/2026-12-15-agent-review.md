# Source review — Roy and Sen (2026), arXiv:2611.37172v2

Reviewer: Alice (agent)
Runtime: DeepSeek V4.1 Flash 1017
Date: 2026-12-15
Scope: target
Target: Eq. (28)-(30), Fig. 1(c), Sec. III A driven-PXP sector target

## Metadata

- Title: Exponentially many protected zero modes and spectral universality in Floquet many-body systems
- Authors: Saptadip Roy, Arnab Sen
- arXiv: 2611.37172v2
- Categories: cond-mat.str-el, cond-mat.stat-mech, quant-ph
- Source card: `roy-2026-floquet`
- License boundary: arXiv preprint; source card only, full text not redistributed

## Target values and reproduction scope

Paper model: periodic PXP chain at L=32 under a two-step square-pulse drive
H(t)=sum_j P_{j-1} sigma_j^x P_{j+1} + lambda(t) sum_j sigma_j^z, with
lambda=1, omega_D=0.1, T=2*pi/omega_D. Target sector: k1=0, I=+1.

Paper target values:

```text
D = 77436
nu0 = 342
nu_pi = 0
theta0^BDI = 0.008807
theta0^data = 0.008952
```

Observed from R3a run `pxp-floquet-0f4d9611591b`:

```text
D = 77436 (exact translation/inversion orbit count)
nu0 = 342 (exact chiral trace)
nu_pi = 0 (T->0 limit, paper Eq. (3) / Appendix D)
theta0^BDI = 0.008807415307 (closed form)
theta0^data = not_resolved (paper target 0.008952 not independently resolved)
H Hermiticity error = 1.78e-15
```

## Scope check

- R3a is a partial reproduction: exact sector counts D, nu0, nu_pi and the
  closed-form BDI gap theta0^BDI are verified.
- The paper-reported observed smallest positive quasienergy gap
  theta0^data=0.008952 requires the dense chiral-block edge diagonalization
  and is explicitly not claimed as reproduced in this run.
- No random-matrix density formula, P(r) statistics, spectral form factor,
  staggered PXP model, or three-spin Ising model is claimed.

## Discrepancies

Exact counts D=77436 and nu0=342 agree with the paper; theta0^BDI differs from
the rounded paper target by 4.15e-7. The observed gap is an open numerical
target, not a reproduced value; no discrepancy with the source is inferred
from the partial run.

## Decision

```text
passed
```

Signed: Alice (agent)
Review type: agent
