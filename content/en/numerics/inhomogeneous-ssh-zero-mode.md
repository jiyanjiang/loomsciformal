## What we computed

We evaluate the exact lattice zero mode of the inhomogeneous open SSH chain
of arXiv:2608.11021v2 for the smooth power-law profile Eq. (13a):

```text
v_r = (p (1 - r/N_c))^alpha
w_r = ((1-p)(r/N_c))^alpha
```

with `p = 1/3`, `alpha = 1/4`, and `N_c = 100, 200, 400, 800, 1600`. The chain
has `2 N_c + 1` sites. We measure the Gaussian zero-mode extension
`xi = sqrt(2 Var(r))` and fit `log xi` versus `log N_c`.

## Why it matters

The paper predicts a universal square-root scaling `xi ~ N_c^(1/2)` for smooth
interfaces separating two gapped phases. This is a direct finite-size test of
that scaling law using the exact lattice zero mode, not a thermodynamic-limit
claim.

## Result

The log-log fit gives:

```text
exponent = 0.503303889
abs error from 1/2 = 0.003303889
R^2 = 0.999993455
```

The maximum residual `|H psi|` is `3.03e-17`. The measured extension agrees
with the analytic Eq. (6) value `sqrt(p(1-p) N_c / alpha)` within about 1.1%
at `N_c = 100` and 0.07% at `N_c = 1600`.

## What was checked

- the exact lattice zero mode is normalized;
- `H psi = 0` on the finite chain;
- the fitted exponent is within the predeclared tolerance `0.05` of `1/2`;
- the measured extension approaches the Eq. (6) formula as `N_c` grows.

## What this does not claim

This is a finite-size, single-profile (`p = 1/3`, `alpha = 1/4`, `q = 1`)
calculation. It does not reproduce the correlation-function collapse,
entanglement-entropy curve, disorder average, `q > 1` generalization, or any
thermodynamic-limit statement. Numerical agreement is not a Lean proof or a
physical confirmation.

## Code and reproduction

The code is under `numerics/inhomogeneous_ssh/`. The run manifest records the
code commit, environment, parameters, output hashes, and validation.
