# Phase 2c self-check — spin to Heisenberg dimer

Date: 2026-12-10  
Scope: second chapter and first composition edge

## Delivered

- `content/en/condensed-matter/heisenberg-dimer.md`
- `content/en/mechanisms/cm-heisenberg-dimer.json`
- `content/en/references.json` (`auerbach-1994`)
- `lean/LoomSciPhys/HeisenbergDimer.lean`
- `cm-spin` composition edge to `cm-heisenberg-dimer`
- generated `data/en` for both chapters

## Composition

```text
cm-spin
  interface: TwoSpinState + singlet/triplet basis
  edge: typed
  ↓
cm-heisenberg-dimer
  H = J S1 · S2
  singlet: -3J/4
  triplet: +J/4
  gap: J
```

The edge status is `typed`: the object and basis interfaces are explicit; no
numerical or experimental validation is claimed.

## Lean

`LoomSciPhys/HeisenbergDimer.lean` defines:

- `twoSpinDot`
- `dimerHamiltonian`
- `twoSpinDot_singlet`
- `twoSpinDot_triplet0`, `twoSpinDot_triplet_plus`, `twoSpinDot_triplet_minus`
- `dimer_singlet_energy`
- `dimer_triplet0_energy`, `dimer_triplet_plus_energy`, `dimer_triplet_minus_energy`
- `dimer_energy_gap`

## Checks

```bash
cd lean
~/.elan/bin/lake build LoomSciPhys
```

Result: `Build completed successfully.`

```bash
python3 scripts/build.py
python3 -m unittest discover -s tests -v
```

Result:

```text
chapters: 2
mechanisms: 2
theorems: 9
formal_status: ['proved']
statement_audit: ['passed']
8 tests OK
```

## Status

- `cm-spin`: 6 theorems, all proved
- `cm-heisenberg-dimer`: 3 theorems, all proved
- composition edge: `typed`
- physical evidence: still open; Lean checks the model, not a material

## Next

- Add `cm-ising-1d` or `cm-ssh` as the next chapter.
- Promote the dimer edge to `verified` only after a domain/composition check.
- Add a CI check that `lake build` and the Python data build stay green.
