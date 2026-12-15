# R3 candidate gate — 2026-12-15

Date: 2026-12-15
Status: K1 completed; post-card gate `footnote` candidate; R3a partial reproduction completed (see R3A record).

## 0. Self-check baseline

Before selecting the next candidate, the current release was checked:

- release `v0.39.0`, notation `v0.1.2`, main commit `41f41fe`, site commit
  `a6df2b4`;
- `scripts/verify.sh` passed: 26 Python tests, 6 numerical models/claims/runs/
  reproductions, 7 migrations, database validation, export parity, Lean 104
  declarations / 3 axioms;
- numerical tests: 29 passed with `numerics/.venv`;
- fact database: 19 sources, 21 chapters, 80 theorems, 306 source refs,
  4 source reviews, 3 knowledge cards, 0 `builds`/`artifacts`/`change_log`
  rows (foundation tables not yet used);
- local site audit: 64 pages, 954 internal references, 0 broken; no `/formal/book/`
  or `/formal/preview/`; knowledge-card feed order is
  `magnon-topological-bands`, `berry-curvature-chern-number`, `bosonic-bdg`;
- live `https://www.loomsci.com/formal/build-info.json` is `v0.39.0` with
  6 models/claims/runs/reproductions and notation `v0.1.2`;
- GitHub Actions: `release` and `verify` for `41f41fe` both successful;
- latest SQLite backup restore test passed;
- latest TAA backup:
  `LoomSci_Formal_Backup_20261214T142501Z.zip`,
  SHA-256 `5527dd85102f3993089abcfa12db3ab3499a74ac0ad63ef8c633906b233777ff`.

No blocking defects were found. Known boundaries remain: mechanism source review
is pending, `evidence_status` is open for numerical claims, and the English
human edition remains frozen.

## 1. Candidate pool

This gate re-evaluates the three remaining papers from the five-paper R1a intake.
No new arXiv scan is claimed here; the existing PDFs and local notation
subsystems are the basis.

| Candidate | Scientific value | Evidence clarity | Base readiness | Reproduction cost | Gate outcome | Decision |
|---|---|---|---|---|---|---|
| `2611.37172` | High: Floquet chiral imbalance / protected modes in driven PXP chain | High: exact symmetry-sector dimension and imbalance, explicit quasienergy gap and BDI saddle-point value | Partial: standard Floquet, PXP and BDI cards are missing | Medium-high: sparse constrained-space matrix, `D=77436`; Chebyshev/Krylov Floquet propagation | `defer_for_base` | **Select as next candidate** for card expansion + R3a bounded reproduction |
| `2612.14696` | High: long-range Ising criticality from finite-entanglement scaling | High: explicit Table I values for `sigma=1` | Low: no iMPS/VUMPS/TMC/finite-entanglement-scaling base; requires bond dimensions up to 1024/1280 | High: GPU-scale tensor-network calculation and transfer-matrix calculus | `defer_for_base` | Hold as later tensor-network candidate |
| `2501.00096` | High: Z2 Dirac spin liquid in generalized Shastry-Sutherland model | Medium-high: many tables/figures and model choices | Low: 2D DMRG/VMC/PSG/pf-FRG framework absent; 58-page multi-method paper | Very high: multi-method 2D many-body program | `defer_for_base` | Hold as long-term 2D research program target |

## 2. Selected candidate — `2611.37172`

### Bounded target

arXiv:2611.37172v2, Fig. 1(c) / Eq. (30) / Sec. III:

```text
driven PXP chain, L = 32, lambda = 1, omega_D = 0.1
sector k1 = 0, I = +1
D = 77436
nu_0 = 342, nu_pi = 0
theta0^BDI = 0.008807
theta0^data = 0.008952
```

The bounded reproduction target is the symmetry-sector dimension, the exact
chiral imbalances `nu_0, nu_pi`, the BDI gap formula from `(D, nu_0)`, and the
smallest positive quasienergy gap of the driven PXP unitary. It explicitly
excludes the random-matrix universality proof, the full spectral-form-factor
analysis, and other models in the paper.

### Why it is the next candidate

- It is finite and bounded: symmetry-sector dimension `77436` is large but
  sparse, unlike the infinite-size iMPS or 2D many-body program.
- It has exact integer checks (`D`, `nu_0`, `nu_pi`) plus a single numerical
  gap target, so failure or success can be judged honestly.
- It reuses the existing Python/NumPy/SciPy numerical stack; no new heavy
  dependency or GPU tensor-network stack is required.
- It connects naturally to the library's existing chiral-symmetry and spectral
  themes while teaching a genuinely new Floquet/constrained-space layer.

### Missing standard knowledge cards (pre-reproduction)

Initial gate outcome:

```text
defer_for_base
```

Missing standard cards to create before reproduction:

1. `floquet-unitary-quasienergy` — periodic Hamiltonian, Floquet unitary,
   quasienergy Brillouin zone, square-pulse protocol;
2. `pxp-constrained-hilbert-space` — Rydberg blockade / PXP Hamiltonian and
   the constrained spin basis;
3. `bdi-chiral-symmetry-spectral-pairing` — chiral symmetry, `Tr(C)`,
   `Tr(CU)`, zero/pi mode pairing, and the BDI gap relation;
4. `floquet-chiral-imbalance` — definition and interpretation of `nu_0`,
   `nu_pi` as chiral imbalances.

After these cards are created, the gate should be re-evaluated; expected final
classification is `footnote` (bounded specialist result), not `library_entry`.
The proposed next work is **K1: create these four standard knowledge cards and
re-run the readiness gate** before starting R3a.

### Main risks

- constructing the `k1=0, I=+1` symmetry sector correctly (translation and
  inversion quantum numbers);
- applying the two-half-cycle Floquet unitary without dense `77436 x 77436`
  storage;
- resolving the smallest positive quasienergy gap near zero with enough
  accuracy to compare with `0.008952` and the `0.008807` BDI saddle-point
  value.

## 3. Decision

```text
selected next candidate: 2611.37172
current gate outcome:    defer_for_base
next action:             K1 standard knowledge-card expansion, then re-gate
not selected now:        2612.14696, 2501.00096 (both held as deferred)
```

No source card, claim, run, review event, notation fusion, or public page is
created by this selection record. No physical confirmation is implied.


## 4. K1 update (2026-12-15)

The four standard knowledge cards were created and added to the chronological
feed:

```text
floquet-unitary-quasienergy
pxp-constrained-hilbert-space
bdi-chiral-symmetry-spectral-pairing
floquet-chiral-imbalance
```

The readiness gate is re-evaluated after card creation:

```text
post-card gate: footnote candidate
R3a allowed:    yes, bounded driven-PXP sector target only
```

The cards are generic standard knowledge; the R3a source card and reproduction
record are not created by K1. R3a targets only `D`, `nu0`, `nu_pi`,
`theta0^BDI`, and `theta0^data` for the `L=32, lambda=1, omega_D=0.1`
driven-PXP sector `k1=0, I=+1`.
