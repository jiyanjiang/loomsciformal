# Source review — Sharma and Pandey (2026), arXiv:2611.25051

Reviewer: Alice (agent)
Runtime: DeepSeek V4.1 Flash 1017
Date: 2026-12-15
Scope: target
Target: Eq. (1)-(20), Sec. III transfer-matrix zero-mode count, Fig. 2/3

## Metadata

- Title: Quantum many-body scars and zero modes in the spin-1 Kitaev chain
- Authors: Ayush Sharma, Jay Pandey
- arXiv: 2611.25051
- Categories: cond-mat.str-el, cond-mat.stat-mech, quant-ph
- Source card: `sharma-2026-spin1-kitaev`
- License boundary: arXiv preprint; source card only, full text not redistributed

## Target and reproduction scope

Paper model: periodic even-length spin-1 Kitaev chain with alternating x/y
bond exchange, local Cartesian basis, conserved bond-charge operators B_j,
and transfer-matrix sector construction. The bounded R4a-1 target is the
exact chiral-index count

```text
N_L = sum_{w in {+1,-1}^L} |Delta_w|
```

over all bond-charge sectors, predicted to equal the Jacobsthal number
`(2^(L+1)+1)/3 = J_{L+1}`.

Observed from run `spin1-kitaev-fa277046cfdf`:

```text
L=4:  N=11     target=11
L=6:  N=43     target=43
L=8:  N=171    target=171
L=10: N=683    target=683
L=12: N=2731   target=2731
L=14: N=10923  target=10923
L=16: N=43691  target=43691
sector dimensions sum to 3^L for every L
max |Delta_w| = 2 for every L
```

The L=8 sector-resolved file contains all 256 bond-charge sectors with
histogram `|Delta| = 0:128, 1:85, 2:43` and total index 171.

## Scope check

- The reproduction covers the exact transfer-matrix chiral-index count only.
- It does not claim weak-disorder saturation by sparse ED, residual
  spatial-symmetry resolution, analytic antipodal zero-mode constructions,
  scar/FSA dynamics, or other results in the paper.
- No digitized figure reproduction is claimed; the target is the explicit
  count law in Eq. (20) and Fig. 2/3.

## Discrepancies

None for this bounded target: every enumerated L=4..16 matches the Jacobsthal
number exactly; sector dimensions match 3^L; the sector chiral index never
exceeds 2.

## Decision

```text
passed
```

Signed: Alice (agent)
Review type: agent
