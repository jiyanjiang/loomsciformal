# Source review pilot — 2026-12-13

Scope: the two sources currently used by numerical paper-table reproductions.

## 1. Wojtkiewicz and Skolasiński (2014)

- Source card: `wojtkiewicz-skolasinski-2014`
- Title: Inequalities between ground-state energies of Heisenberg models
- Authors: Jacek Wojtkiewicz, Rafał Skolasiński
- Year: 2014
- arXiv: `1410.5322`
- DOI: `10.1016/j.physa.2014.09.042`
- Target: Table I, open-chain ground-state energies
- Values checked:

```text
N = 6    -2.493577133888
N = 8    -3.374932598688
N = 10   -4.258035207283
```

Technical audit:

- [x] metadata matches the arXiv record;
- [x] Table I contains the three transcribed values;
- [x] the values are compared to the same N = 6, 8, 10 open-chain model;
- [x] the reproduction is finite-size only;
- [x] no full-paper or figure reproduction is claimed;
- [x] license boundary is recorded;
- [x] source status was upgraded by a stored agent review event signed by Alice.

Disposition: `technical_audit: passed`; `review_status: reviewed` by Agent Alice (2026-12-14); human review optional.

## 2. Moreno et al. (2016)

- Source card: `moreno-2016-co-domain-wall`
- Title: Temperature-dependent exchange stiffness and domain wall width in Co
- Authors: R. Moreno, R. F. L. Evans, S. Khmelevskyi, M. C. Muñoz,
  R. W. Chantrell, O. Chubykalo-Fesenko
- Year: 2016
- DOI: `10.1103/PhysRevB.94.104433`
- Target: Table II, T = 0 K HCP Co Bloch domain-wall widths
- Values checked:

```text
Turek et al.      xy = 28.49 nm    c-axis = 29.60 nm
Kvashnin et al.   xy = 23.42 nm    c-axis = 23.70 nm
This work         xy = 24.88 nm    c-axis = 25.96 nm
```

Additional convention:

```text
K = 0.53e6 J/m3
delta = pi sqrt(A/K)
```

Technical audit:

- [x] metadata matches the DOI/OpenAlex record;
- [x] Table II contains the six transcribed values;
- [x] the anisotropy value is stated in the paper;
- [x] the comparison target is the analytic zero-temperature table, not a
  full atomistic simulation;
- [x] the 1D LLG model is not described as a 2D/3D material study;
- [x] the source card records that the full text is not redistributed;
- [x] source status was upgraded by a stored agent review event signed by Alice.

Disposition: `technical_audit: passed`; `review_status: reviewed` by Agent Alice (2026-12-14); human review optional.

## 3. What this pilot establishes

- The bibliographic records resolve.
- The target tables are correctly identified.
- The transcribed values match the accessible PDFs.
- The reproduction scope is narrow and stated.
- The source cards carry a technical audit and a signed agent review event.

## 4. What remains open

- Human spot-check is optional governance, not a per-source blocker.
- A decision on whether the `technical_audit` fields should become part of the
  public source schema or remain an extension.
- Review of the formal mechanism sources (`sakurai-2020`, `auerbach-1994`,
  `su-schrieffer-heeger-1979`, etc.), which is a separate and larger task.
- Updating `source_review_status` only from stored review events.
