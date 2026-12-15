# R4 candidate refresh and gate selection — 2026-12-15

Date: 2026-12-15
Status: K2 completed; post-card gate is `footnote` candidate; R4a checkpoint 1 defined and started.

## 1. Refresh source and screening

Local data source: `/Users/jiyanjiang/Downloads/arxiv_delta/` parquet shards
(the parquet shards are the source of truth; the derived DuckDB index was not
used directly in this pass). Corpus snapshot:

```text
rows:             502,118
record_kind:      new 386,376 / update 115,742
max datestamp:    2026-12-11
max submission:   2026-12-10
```

No newer OAI harvest was performed in R4; the corpus is the local 2026-12-14
snapshot. The derived DuckDB file could not be opened by the available local
DuckDB Python versions (storage version mismatch), so all queries were run
directly against the parquet shards.

Screening filter:

- `record_kind = 'new'`;
- submission date from 2026-10-15 onward;
- primary categories: `cond-mat.str-el`, `cond-mat.stat-mech`,
  `cond-mat.mes-hall`, `cond-mat.supr-con`, `cond-mat.mtrl-sci`;
- pool: 6,645 records;
- title/abstract keyword scoring (exact diagonalization, finite-size, SSH,
  free fermion, spin chain, Bethe ansatz, zero mode, Floquet/PXP, magnon,
  Chern/Berry, transfer matrix; with penalties for large-scale tensor-network,
  2D material, experiment, and Monte-Carlo-only work);
- the top ~16 candidates were inspected in full abstract; PDFs were downloaded
  sequentially with pauses for three finalists:

| arXiv | Pages | PDF SHA-256 | Title |
|---|---:|---|---|
| `2611.25051` | 25 | `592b16d864f01a4c564b844c9d1f7c9826f6fe66eb96fc78978115d559f0a58e` | Quantum many-body scars and zero modes in the spin-1 Kitaev chain |
| `2607.01344` | 25 | `3d0f229c494047245bb8e7fea23c0f89682341c1146a39136fc2b7d40b144e04` | Quantum Tunneling-induced Hybridization and Coherent Dynamics of Jackiw-Rebbi Zero Modes in a Modified Su-Schrieffer-Heeger Chain |
| `2611.21227` | 5 | `e515dfde88ee77a8a20991ae7ad7fdf28db5200da93e6251ec881ef5572c81cd` | Low-energy states of a Su-Schrieffer-Heeger chain connected perpendicularly to a metallic lead |

## 2. Updated gate criteria (MBP 32GB)

Because R3a showed that an apparently small sector (`D=77436`) can still have
a dense `D/2=38547` spectral edge that is impractical for matrix-free edge
extraction, R4 adds explicit **sub-target resolvability** and **local-memory
feasibility** gates:

```text
1. local target resolvability:
   sparse/analytic/small-matrix target; no dense >5k spectral edge required;
2. clear evidence target:
   explicit equation, count, scaling, or finite-size benchmark;
3. stack reuse:
   spin/Fock/SSH/tight-binding/small sparse ED fits existing NumPy/SciPy stack;
4. knowledge-card yield:
   can expose 2-4 standard prerequisite cards;
5. cost under 32GB:
   matrix dimensions and memory fit comfortably on the MBP 32GB;
6. library value:
   specialist footnote or textbook-adjacent result; not routine application.
```

## 3. Gate table

| Candidate | Target clarity | Stack fit | Local 32GB feasibility | Evidence value | Knowledge-card yield | Cost | Gate outcome | Decision |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `2611.25051` | 5 | 5 | 4 | 5 | 5 | 4 | `defer_for_base` | **Select as next candidate** (R4a after K2) |
| `2607.01344` | 4 | 5 | 5 | 4 | 4 | 5 | `defer_for_base` | Strong runner-up / backup |
| `2611.21227` | 5 | 4 | 5 | 3 | 3 | 5 | `knowledge_card` / `footnote` candidate | Low-cost backup |
| `2612.14696` | 5 | 2 | 2 | 5 | 3 | 1 | `defer_for_base` | Hold (iMPS/VUMPS χ~1024/1280 too expensive) |
| `2501.00096` | 4 | 1 | 1 | 5 | 2 | 1 | `defer_for_base` | Hold (2D DMRG/VMC/PSG/pf-FRG) |

## 4. Selected candidate — `2611.25051`

### Why selected

- It fits the library's core spin/chiral/zero-mode themes directly.
- The paper gives an exact zero-mode counting law for even periodic spin-1
  Kitaev chains: the chiral-imbalance lower bound is the Jacobsthal number
  `N_L = (2^(L+1)+1)/3 = J_{L+1}`, and it reports an analytic construction of
  `2^(L/2)` antipodally correlated zero modes.
- The paper's numerical checks use sector-resolved sparse exact diagonalization
  and transfer matrices; even the largest cited sector example (`L=24`,
  sector dimension `10402`) is small enough for the local 32GB machine.
- It gives a clean bounded R4a target without the dense-edge-spectrum risk of
  R3a.
- It can naturally create standard knowledge cards for spin-1 Kitaev chains,
  bond-charge sectors, chiral zero-mode counting, and PXP-like scars/FSA.

### Initial gate and missing standard cards

```text
initial gate outcome: defer_for_base
```

Missing standard cards to create before reproduction (K2):

1. `spin-one-kitaev-chain` — spin-1 Kitaev chain Hamiltonian and Cartesian
   basis;
2. `bond-charge-sector-decomposition` — local parity/bond operators and
   sector labels `w`;
3. `chiral-zero-mode-counting` — chiral-subspace imbalance and zero-mode
   counting / transfer-matrix logic;
4. `quantum-many-body-scars-fsa` — PXP-like scar sectors and the
   forward-scattering approximation.

After K2 cards, re-run the gate; expected final classification is `footnote`
(specialist exact zero-mode/scar result), not `library_entry` and not physical
confirmation.

### Provisional R4a bounded target (to be locked after K2/PDF)

- Verify the Jacobsthal zero-mode count `N_L=(2^(L+1)+1)/3` for even periodic
  spin-1 Kitaev chains in the clean/weakly disordered sector-resolved setup;
- verify the chiral-subspace sector dimensions and zero-mode count for at
  least one explicit finite-size sector (e.g. the paper's `L=8` sector table
  or the `L=24` sector dimension `10402` example);
- optionally verify one analytic antipodally correlated zero mode and its
  overlap with the zero-energy eigenspace;
- do not attempt the full many-body scarring/FSA phenomenology or all sector
  scans in R4a unless a separate bounded target is locked.

### Main risks

- reproducing the full sector-resolved numerical count for all `L` requires
  efficient constrained-sector basis generation (not full `3^L` diagonalization);
- the paper has several scar sectors and FSA constructions; R4a must keep the
  target to exact zero-mode counting/construction, not a full scar survey;
- a new notation subsystem and fusion will be needed after the PDF target
  details are extracted.

## 5. Decision

```text
selected next candidate: 2611.25051
current gate outcome:    defer_for_base
next action:             K2 standard knowledge-card expansion, then re-gate
runner-up:               2607.01344
low-cost backup:         2611.21227
held high-cost:          2612.14696, 2501.00096
```

No source card, claim, run, review event, notation fusion, or public page is
created by this selection record.


## 6. K2 update and R4a checkpoint plan (2026-12-15)

K2 standard knowledge cards created and added to the feed:

```text
spin-one-kitaev-chain
bond-charge-sector-decomposition
chiral-zero-mode-counting
quantum-many-body-scars-fsa
```

The post-card gate is:

```text
post-card gate: footnote candidate
R4a allowed:    yes, bounded exact-count target only
```

R4a checkpoint plan (to avoid open-ended work):

```text
R4a-1 (current bounded checkpoint):
  - lock and record the transfer-matrix target from arXiv:2611.25051;
  - compute the chiral-index lower bound N_L = sum_w |Delta_w| over all
    2^L bond-charge sectors for even L = 4,6,8,10,12,14,16;
  - verify N_L = (2^(L+1)+1)/3 = Jacobsthal J_{L+1};
  - verify sector dimensions sum to 3^L and per-sector |Delta_w| <= 2;
  - record the L=8 sector-resolved table;
  - stop at this checkpoint.

R4a-2 (not started; requires a new bounded decision):
  - sparse exact-diagonalization saturation check with weak bond disorder;
  - ancilla-free zero-mode construction overlap check;
  - full scar/FSA analysis excluded.
```
