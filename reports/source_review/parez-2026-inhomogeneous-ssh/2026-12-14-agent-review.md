# Source review — Parez et al. (2026), arXiv:2608.11021v2

Reviewer: Alice (agent)
Runtime: DeepSeek V4.1 Flash 1017
Date: 2026-12-14
Scope: target
Target: Eq. (6)-(7), Eq. (13a), and the finite-size zero-mode scaling target

## Metadata

- Title: Universal scaling of spatially extended zero modes in inhomogeneous SSH chains
- Authors: Gilles Parez, Nicolas Crampé, Quentin Labriet, Lucia Morey, Luc Vinet
- arXiv: 2608.11021v2
- Categories: cond-mat.str-el, cond-mat.stat-mech, quant-ph
- Source card: `parez-2026-inhomogeneous-ssh`
- License boundary: arXiv preprint; source card only, full text not redistributed

## Target values and reproduction scope

Paper model: open inhomogeneous SSH chain with N unit cells and 2N+1 sites,
intra-cell hopping v_n, inter-cell hopping w_n. Power-law profile Eq. (13a):

```text
v_n = (p (1 - n/N))^alpha
w_n = ((1-p)(n/N))^alpha
```

R1 test: p = 1/3, alpha = 1/4; N = 100, 200, 400, 800, 1600.
Observable: Gaussian zero-mode extension xi = sqrt(2 Var(n)) in unit cells;
fit log xi = alpha_fit log N + const.

Observed from the run manifest:

```text
fit exponent = 0.503303888644
abs exponent error vs 1/2 = 0.003303888644
max |H psi| residual = 3.03e-17
R^2 log-log = 0.999993455
```

The paper's Eq. (6) formula xi = sqrt(p(1-p)N/alpha) matches the measured
extension within 1.1% at N=100 and 0.07% at N=1600; the fit exponent is within
the predeclared tolerance 0.05 of 1/2.

## Scope check

- The reproduction covers the q=1, alpha=1/4, p=1/3 scaling target only.
- The lattice zero mode is checked against H psi = 0 on the finite chain.
- No entanglement-entropy curve, correlation collapse, disorder average, or
  q>1 derivative-order target is claimed.
- No thermodynamic-limit claim is made.
- The PDF figure is not digitized; this is an equation/observable reproduction.

## Discrepancies

None for the primary target. The finite-size corrections (1% at N=100) are
consistent with the stated tolerance and with a 1/N correction.

## Decision

```text
passed
```

Signed: Alice (agent)
Review type: agent
