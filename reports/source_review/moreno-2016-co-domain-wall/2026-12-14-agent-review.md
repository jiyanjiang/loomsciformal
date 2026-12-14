# Source review — Moreno et al. (2016)

Reviewer: Alice (agent)
Runtime: DeepSeek V4.1 Flash 1017
Date: 2026-12-14
Scope: target
Target: Table II, T = 0 K HCP Co Bloch domain-wall widths

## Metadata

- Title: Temperature-dependent exchange stiffness and domain wall width in Co
- Authors: R. Moreno, R. F. L. Evans, S. Khmelevskyi, M. C. Muñoz,
  R. W. Chantrell, O. Chubykalo-Fesenko
- Year: 2016
- DOI: 10.1103/PhysRevB.94.104433
- Source card: `moreno-2016-co-domain-wall`

## Target values

```text
Turek et al.      xy = 28.49 nm    c-axis = 29.60 nm
Kvashnin et al.   xy = 23.42 nm    c-axis = 23.70 nm
This work         xy = 24.88 nm    c-axis = 25.96 nm
```

Anisotropy used by the paper: `K = 0.53e6 J/m3`.

## Scope check

- The source is used for the T = 0 K HCP Co Bloch-wall table.
- The reproduction uses the analytic relation `delta = pi sqrt(A/K)`.
- The 1D LLG model is not presented as a full atomistic or finite-element
  reproduction.
- No finite-temperature claim is made.

## Not reproduced

- The temperature-dependent exchange stiffness curves.
- The atomistic Langevin dynamics.
- The FCC table.
- Any claim that the 1D model is a complete Co material simulation.

## Discrepancies

None.

## Decision

```text
passed
```

Signed: Alice (agent)
Review type: agent
