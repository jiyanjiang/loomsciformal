# LoomSci Formal — frontier taxonomy

Version: 0.1.0
Status: active
Last updated: 2026-12-14
Scope: intake taxonomy for condensed-matter theory and magnetism preprints.

## 1. Primary categories

A paper gets one primary category and optional cross-cutting tags.

| Category | Typical arXiv | Scope | Current library anchor |
|---|---|---|---|
| `strongly-correlated` | `cond-mat.str-el` | spin chains, Hubbard, many-body spectra, DMRG/MPS, entanglement | Part I spin models, Part III SSH/Fock/zero modes, Heisenberg DMRG |
| `statistical-physics` | `cond-mat.stat-mech` | finite-temperature, dynamics, stochastic processes, phase transitions | LLG relaxation, finite-size numerical evidence |
| `hall-effect` | `cond-mat.mes-hall` | quantum/anomalous Hall, topological edges, transport, response | SSH chiral symmetry and finite-chain zero modes |
| `superconductivity` | `cond-mat.supr-con` | pairing, BdG, gaps, superconducting mechanisms | new capability; start from a concrete target |
| `magnetism` | `cond-mat.str-el`, `cond-mat.mtrl-sci`, `cond-mat.mes-hall` | spin models, domain walls, micromagnetics, magnetic materials | Heisenberg dimer/triangle, LLG, Co domain wall |

"etc." is intentionally not expanded now. Add a category only when a concrete
reproduction needs it and the scope owner approves the taxonomy change.

## 2. Cross-cutting tags

Use only when useful for search:

- `topology`
- `symmetry`
- `numerical`
- `formalism`
- `thermodynamics`
- `dynamics`

Tags do not replace the primary category and do not affect status axes.

## 3. Preprint identity fields

Every preprint source card or note should record:

- arXiv ID;
- version (`v1`, `v2`, ...) when known;
- submission date and retrieval date;
- primary category and cross-cutting tags;
- license/redistribution boundary;
- preprint status (`preprint`; state that peer review is not assumed);
- data/code availability if any.

If existing source fields cannot hold a necessary field, record it in `notes`
and propose a minimal schema change only after the R1 pilot demonstrates the
need.

## 4. Intake scoring

For R1/R2 candidate selection, score each candidate:

| Criterion | Question |
|---|---|
| Target clarity | Is there one table, figure, number, or equation with a clear comparison? |
| Fit to current library | Can the model be expressed using existing capabilities, or with one small extension? |
| Reproducibility | Are parameters, conventions, and data sufficient to reproduce? |
| Evidence value | Does reproduction test a meaningful claim rather than a trivial restatement? |
| Cost | Can the target be reproduced in a bounded run without a new platform? |

Prefer a paper that can fail honestly over a vague paper that invites
overclaiming.

## 5. Selection rules

- One paper, one primary target per R1 attempt.
- Prefer preprints from the last 12 months at intake time.
- Do not choose a paper only because its result is likely to agree.
- Do not add a new category or model merely to fill a matrix cell.
- Record rejected candidates only in an internal note, not as fact entries.
