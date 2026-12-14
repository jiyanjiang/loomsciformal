# M0 notation audit — v0.1.0

Date: 2026-12-14
Scope: existing 21 chapters, Chinese overlays, mechanism cards, and current
notation-relevant library files.
Status: first seed audit and migration complete.

## 1. Finding

The main collision in the existing finite-system / Fock chapters was `N`:

1. `N` was used for the number of single-particle modes or lattice sites
   (`N = 2M + 2` in the unified SSH chain; `N`-mode Fock space).
2. `N` was also used for the total particle-number operator
   (`N H_F = H_F N`, `N |S> = |S| |S>`).

The raw audit found 12 affected English/Chinese chapter files and 3 mechanism
card field keys (`N` in total-number objects).

## 2. Canonical decision

The v0.1.0 mother registry resolves the collision without forcing a new
site-count symbol:

```text
N       -> number of single-particle modes or lattice sites
\hat N  -> total particle-number operator
```

This preserves the established finite-size notation (`N = 6, 8, 10`,
`N`-mode Fock space, `N = 2M + 2`) while making the operator explicit.

## 3. Migration applied

Reader-facing chapter sources migrated:

- `content/en/condensed-matter/ssh-many-body.md`
- `content/en/condensed-matter/ssh-spectrum.md`
- `content/en/condensed-matter/ssh-six.md`
- `content/en/condensed-matter/ssh-chain-spectrum.md`
- `content/en/condensed-matter/ssh-chain.md`

Chinese overlays migrated:

- `content/zh/condensed-matter/ssh-many-body.zh.json`
- `content/zh/condensed-matter/ssh-spectrum.zh.json`
- `content/zh/condensed-matter/ssh-six.zh.json`
- `content/zh/condensed-matter/ssh-chain-spectrum.zh.json`
- `content/zh/condensed-matter/ssh-chain.zh.json`

Mechanism card fields migrated from key `N` to `\hat N` in:

- `content/en/mechanisms/cm-ssh-many-body.json`
- `content/en/mechanisms/cm-ssh-spectrum.json`
- `content/en/mechanisms/cm-ssh-chain-spectrum.json`

Exercise overlay migrated from `N_hat` to canonical `\hat N`:

- `content/zh/part-2/problem-set-2.md`

`ssh-chain.md` retains `N = 2M + 2` (site count) and now uses `\hat N` for the
number operator.

## 4. Remaining notation work (not silently ignored)

- `a_i`, `a_i^\dagger` in the CAR chapters are recorded as aliases of
  canonical `c_i`, `c_i^\dagger`; the alias migration is intentionally left
  for the next notation version.
- Numerical pages use `N` for finite Heisenberg chain length and for LLG/Co
  mesh size (`N = 64, 128, 256`). These are domain-specific occurrences; map
  and migrate them in N0.2 or when the first numerical paper subsystem is
  fused.
- Lean implementation identifiers such as `NModeState N` are code names, not
  reader-facing canonical symbols; they remain unchanged.

## 5. Checks

- `python3 scripts/notation.py validate` passes for v0.1.0.
- `tests/test_notation.py` checks registry validation, `N` vs `\hat N`, and
  templates.
- `scripts/verify.sh` runs `notation.py validate` as a gate.
- No operator-`N` patterns remain in the migrated chapter prose; remaining
  `N` occurrences represent mode/site count or numerical sizes.
