# Source review — Li, Hou, and Luo (2026), arXiv:2612.09703v1

Reviewer: Alice (agent)
Runtime: DeepSeek V4.1 Flash 1017
Date: 2026-12-14
Scope: target
Target: Eq. (6)-(7), Eq. (10)-(11), Fig. 5 / Sec. III C sector IV Chern tuple

## Metadata

- Title: Magnon topology in dice-lattice Kitaev magnets: Flat-band constraints and distinct transverse responses
- Authors: Houlin Li, Zhongfu Hou, Qiang Luo
- arXiv: 2612.09703v1
- Categories: cond-mat.str-el
- Source card: `li-2026-dice-magnon`
- License boundary: arXiv preprint; source card only, full text not redistributed

## Target values and reproduction scope

Paper model: [111]-polarized dice-lattice J-K-Gamma-Gamma-prime spin model in
linear spin-wave theory. The bounded R2a target is the representative sector IV
point:

```text
J = 0
(K, Gamma, Gamma_prime)/E0 = (0, 0.8570, -0.5153)
hbar = h/(E0 S) = 8
(C1, C2, C3) = (2, -3, 1)
```

The six-mode bosonic BdG matrix uses Eq. (6)-(7). Berry curvature uses Eq. (10)
with `V_mu = dH/dk_mu - i[R_mu, H]`, and Chern numbers use Eq. (11) with
`(a1 x a2)_z > 0`.

Observed from run `dice-magnon-9d0fc6a41e41`:

```text
finest mesh N = 48:
  (C1, C2, C3) = (2.000046084, -3.000082861, 1.000036778)
  max |C - target| = 8.2861e-05
  |C1 + C2 + C3| = 1.71e-14
FHS cross-check at N = 24:
  (C1, C2, C3) = (2.000000000, -3.000000000, 1.000000000)
  max error = 2.22e-15
```

Diagnostics on the N=48 mesh also match the paper's stated values:

```text
direct gaps       = 0.04201, 0.03517   (paper: ~0.042, ~0.035)
global gaps       = 0.01746, 0.0       (paper: ~0.0174, 0)
middle bandwidth  = 0.10954            (paper: ~0.1096)
```

## Scope check

- The reproduction covers the single sector IV parameter point and the ordered
  Chern tuple only.
- The calculation uses the full six-mode bosonic BdG problem, paraunitary
  normalization `v^dagger eta v = sigma`, analytic derivatives for the velocity
  vertex, and a gauge-invariant link-variable cross-check.
- No full phase diagram, flat-band cancellation manifold, ribbon edge spectrum,
  thermal Hall coefficient, or spin Nernst coefficient is claimed.
- The paper figure is not digitized; this is an equation and observable
  reproduction.
- The pre-card readiness gate produced three standard knowledge cards
  (`bosonic-bdg`, `berry-curvature-chern-number`, `magnon-topological-bands`),
  and the post-card decision is `footnote`.

## Discrepancies

None for the primary target. The smallest-mesh raw integrals are not integer
(N=12 max error 0.42), but the rounded tuple is stable from N=12 onward and the
raw error falls to 8.29e-5 at N=48; the FHS link-variable cross-check gives the
integer tuple to floating-point precision.

## Decision

```text
passed
```

Signed: Alice (agent)
Review type: agent
