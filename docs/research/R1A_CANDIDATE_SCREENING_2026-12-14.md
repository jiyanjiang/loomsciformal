# R1a — preprint candidate screening and target lock

Date: 2026-12-14
Status: screening complete; primary candidate proposed for scope-owner approval
Data source: local `arxiv_delta` DuckDB only (no web search)
Database: `/Users/jiyanjiang/Downloads/arxiv_delta/arxiv_2026.duckdb`
Database build: 2026-12-14 18:08 local; 502,118 rows; max datestamp
2026-12-11; max submission_date 2026-12-10.

## 1. Freshness check

The database was incremented from max datestamp `2026-11-23` to
`2026-12-11`. The 2026-12-14 OAI window returned `noRecordsMatch`, so today's
announcement is not yet in the local corpus. The DuckDB index was rebuilt
atomically after the parquet update.

Metadata limitation: several newly fetched records have an empty `authors`
field in the delta database. The source card for the selected paper must fill
authors from the paper record/PDF during R1, not by guessing.

## 2. Screening scope

- primary categories: `cond-mat.str-el`, `cond-mat.stat-mech`,
  `cond-mat.mes-hall`, `cond-mat.supr-con`, `cond-mat.mtrl-sci`;
- `record_kind = 'new'`;
- submission date from 2026-11-10 onward;
- pool: 2,741 records; narrow title/abstract screen: 377 records;
- preference: exact model, clear observable, bounded numerical target, fit to
  current SSH/spin/Fock/numerical stack.

## 3. Shortlist

Scoring is 1–5 for each criterion.

| Rank | arXiv | Title | Category | Target clarity | Fit | Reproducibility | Evidence value | Cost | Total |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `2608.11021` | Universal scaling of spatially extended zero modes in inhomogeneous SSH chains | str-el / stat-mech / quant-ph | 5 | 5 | 5 | 5 | 4 | **24/25** |
| 2 | `2612.14696` | Resolving the Criticality of the Long-Range Antiferromagnetic Ising Chain by Finite-Size Scaling with Infinite Boundary Conditions | stat-mech / str-el | 5 | 3 | 3 | 5 | 2 | **18/25** |
| 3 | `2611.37172` | Exponentially many protected zero modes and spectral universality in Floquet many-body systems | str-el / stat-mech / quant-ph | 4 | 3 | 4 | 4 | 3 | **18/25** |
| 4 | `2612.09703` | Magnon topology in dice-lattice Kitaev magnets: Flat-band constraints and distinct transverse responses | str-el | 4 | 2 | 4 | 3 | 3 | **16/25** |
| 5 | `2501.00096` | Evidence for a Z2 Dirac spin liquid in the generalized Shastry-Sutherland model | str-el / mes-hall / mtrl-sci | 4 | 2 | 2 | 5 | 1 | **14/25** |

### Why not the others as R1

- `2612.14696`: excellent quantitative target, but infinite-boundary-condition
  MPS/transfer-matrix machinery is a larger numerical extension than R1 needs.
- `2611.37172`: good zero-mode/Floquet target, but introduces a new Floquet
  code path and spectral-ensemble checks before the first loop is proven.
- `2612.09703`: clear theory result, but requires linear spin-wave and
  transport response; less direct reuse of the current SSH/Fock stack.
- `2501.00096`: high-value QSL result, but multimethod DMRG/VMC/FRG is far
  beyond a one-paper R1 pilot.

## 4. Proposed primary candidate

**`2608.11021` — Universal scaling of spatially extended zero modes in
inhomogeneous SSH chains.**

Metadata recorded locally:

```text
submission_date: 2026-12-10
datestamp:       2026-12-11
categories:      cond-mat.str-el cond-mat.stat-mech quant-ph
record_kind:     new
```

Metadata caveat: the arXiv ID prefix `2608` suggests an August 2026
submission, while the local delta record reports `submission_date
2026-12-10`. Treat the local date as unverified and confirm the version/date
when the source card is created in R1b.

Abstract-level result:

- smooth hopping interfaces with sign-changing effective mass and nonzero
  gradient;
- the exact lattice zero mode has spatial extension scaling as the square root
  of the system size, independent of microscopic interface details;
- the result generalizes when the first nonvanishing derivative of the mass
  profile has odd order `q`;
- ground-state correlations cross over from algebraic to exponential decay;
- entanglement entropy grows logarithmically with the emergent length.

Why this is R1-appropriate:

- it directly extends the existing SSH/zero-mode/Fock library;
- the primary observable is a single scaling exponent, not a full paper;
- exact diagonalization can be used at finite sizes;
- a negative or partially matching result is informative;
- it can reuse the existing `ssh_chain_ed` model conventions and C1 Part III
  zero-mode language.

## 5. Target lock

### Primary target

**Reproduce the `q = 1` zero-mode spatial-extension scaling exponent for a
smooth inhomogeneous SSH interface.**

Pre-declared measurement:

```text
model:       finite open inhomogeneous SSH chain
interface:   smooth hopping/mass profile, sign-changing mass,
             nonzero gradient at the interface
observable:  zero-mode spatial extension ell(L)
sizes:       several finite L values, decided before the fit
fit:         log ell(L) = alpha log L + const
target:      alpha = 1/2
tolerance:   |alpha - 1/2| <= 0.05, unless the paper states a tighter value
verdict:     reproduced / partial / flagged / not_reproduced
```

The tolerance is frozen before inspecting the computed exponent. If the PDF
defines the extension or the profile differently, record the definition in the
target note and adjust only before the production run.

### Secondary target (not an R1 blocker)

- check the `q`-dependence for at least one odd `q > 1` if the paper gives an
  explicit convention;
- check the logarithmic growth of entanglement entropy with the emergent
  length if the finite-size data are stable enough.

### Not claimed in R1

- no thermodynamic-limit proof;
- no full paper or figure replication;
- no material-specific claim;
- no Lean theorem unless a small statement is independently formalizable;
- no promotion to `confirmed`.

## 6. R1b implementation plan

1. Retrieve the paper's exact profile definition and identify the target
   equation/figure. The local delta database is metadata-only; no cached PDF
   exists for `2608.11021`.
2. Add a bounded numerical model for the inhomogeneous SSH chain. Prefer a
   new package over modifying the existing uniform claim code until the target
   is validated.
3. Compute zero-mode extension versus `L`, fit the exponent, and record the
   result with a manifest if it becomes a numerical claim.
4. Run a source review (technical audit + Agent Alice review) and record
   limitations.
5. If the result stands, create the source card, claim/model/run/reproduction,
   and a short C1 evidence note; then release.

## 7. Decision requested

Approve `2608.11021` as the R1 paper and the `alpha = 1/2` scaling target. If
approved, the next task is **R1b: paper profile extraction + numerical
reproduction**, not a broader model expansion.
