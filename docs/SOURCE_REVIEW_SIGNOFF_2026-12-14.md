# Source review sign-off packet

Date: 2026-12-14
Status: Agent review completed by Alice on 2026-12-14. Human review is
optional governance, not a per-source blocker.

## 1. Wojtkiewicz and Skolasiński (2014)

- Source card: `wojtkiewicz-skolasinski-2014`
- Title: Inequalities between ground-state energies of Heisenberg models
- Authors: Jacek Wojtkiewicz, Rafał Skolasiński
- Year: 2014
- arXiv: `1410.5322`
- DOI: `10.1016/j.physa.2014.09.042`
- Target: Table I, open-chain ground-state energies
- Technical audit: `passed` (2026-12-13)
- Reproduction: `rep-heisenberg-dmrg`

Verified values:

```text
N = 6    -2.493577133888
N = 8    -3.374932598688
N = 10   -4.258035207283
```

Agent review:

```text
Reviewer:       Alice (agent)
Runtime:        DeepSeek V4.1 Flash 1017
Date:           2026-12-14
Source version: arXiv:1410.5322 / DOI 10.1016/j.physa.2014.09.042
Target:         Table I
Decision:       [x] reviewed   [ ] flagged   [ ] keep pending
Report:         reports/source_review/wojtkiewicz-skolasinski-2014/2026-12-14-agent-review.md
Report SHA-256: e5cd2d1599e7906acecf06e8e6b8d84069da49bf2fbd02cc67e09acbaa97d692
```

## 2. Moreno et al. (2016)

- Source card: `moreno-2016-co-domain-wall`
- Title: Temperature-dependent exchange stiffness and domain wall width in Co
- Authors: R. Moreno, R. F. L. Evans, S. Khmelevskyi, M. C. Muñoz,
  R. W. Chantrell, O. Chubykalo-Fesenko
- Year: 2016
- DOI: `10.1103/PhysRevB.94.104433`
- Target: Table II, T = 0 K HCP Co Bloch domain-wall widths
- Technical audit: `passed` (2026-12-13)
- Reproduction: `rep-co-domain-wall-2016`

Verified values:

```text
Turek et al.      xy = 28.49 nm    c-axis = 29.60 nm
Kvashnin et al.   xy = 23.42 nm    c-axis = 23.70 nm
This work         xy = 24.88 nm    c-axis = 25.96 nm

K = 0.53e6 J/m3
```

Agent review:

```text
Reviewer:       Alice (agent)
Runtime:        DeepSeek V4.1 Flash 1017
Date:           2026-12-14
Source version: DOI 10.1103/PhysRevB.94.104433
Target:         Table II
Decision:       [x] reviewed   [ ] flagged   [ ] keep pending
Report:         reports/source_review/moreno-2016-co-domain-wall/2026-12-14-agent-review.md
Report SHA-256: 1c62c4cc7f70f8324de4a30dc317f36d31926883e394ed4bbe39d03c4b5efc38
```

## 3. After sign-off

If an agent or human reviewer signs `reviewed`:

1. update `library/sources/<source_id>.json` `review_status` to `reviewed`;
2. record the reviewer/date in the source card notes or a review record;
3. re-import the fact database;
4. re-export and re-build;
5. update any claim-level `source_review_status` only when its source set is
   fully reviewed;
6. do not promote `evidence_status` or `confirmed` by this action alone.

If a reviewer signs `flagged`, record the discrepancy and keep the affected
claims out of any `reviewed` promotion.

## 4. What cannot be automated

- the reviewer identity;
- the signature;
- the final reviewer decision;
- the acceptance of a discrepancy.

The build system must never set `review_status: reviewed` without a stored
review event, reviewer type, reviewer id, and report hash.
