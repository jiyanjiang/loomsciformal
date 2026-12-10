# Phase 2b self-check — Mathlib and spin formalization

Date: 2026-12-10  
Scope: Mathlib staging and `LoomSciPhys/Spin.lean`

## Toolchain

```text
Lean 4.12.0
Lake 5.0.0
Mathlib v4.12.0
```

Mathlib was added to `lean/lakefile.lean` and staged with the precompiled
cache. The project does not build Mathlib from source.

The native `lake exe cache` binary hit a local macOS dyld error on this machine.
The same cache source was run through the Lean interpreter instead:

```bash
lake env lean --run .lake/packages/mathlib/Cache/Main.lean get
```

It downloaded and decompressed 5,134 cached files successfully.

## Lean content

`lean/LoomSciPhys/Spin.lean` defines:

- `SpinHalf`, `up`, `down`;
- `pauliX`, `pauliY`, `pauliZ`, `pauli`;
- `spinX`, `spinY`, `spinZ`, `spin`, `spinPlus`, `spinMinus`;
- `totalSpinSq`;
- `TwoSpin`, `twoSpinSx`, `twoSpinSy`, `twoSpinSz`, `twoSpinSq`;
- normalized `singlet`, `triplet0`, `tripletPlus`, `tripletMinus`.

Kernel-checked statements:

- `pauli_algebra`
- `spin_commutation`
- `casimir_spin_half`
- `sz_up`, `sz_down`
- `ladder_plus_down`, `ladder_plus_up`
- `ladder_minus_up`, `ladder_minus_down`
- `two_spin_singlet_sq`, `two_spin_triplet0_sq`
- `two_spin_triplet_plus_sq`, `two_spin_triplet_minus_sq`
- `two_spin_singlet_sz`, `two_spin_triplet0_sz`
- `two_spin_triplet_plus_sz`, `two_spin_triplet_minus_sz`

## Checks

```bash
cd lean
~/.elan/bin/lake build
```

Result:

```text
Build completed successfully.
```

```bash
python3 scripts/build.py
python3 -m unittest discover -s tests -v
```

Result:

```text
chapters: 1
mechanisms: 1
theorems: 6
formal_status: ['proved']
statement_audit: ['passed']
8 tests OK
```

## Status

All six `cm-spin` theorem statements are marked:

```text
formal_status: proved
statement_audit: passed
lean_file: LoomSciPhys/Spin.lean
```

Physical evidence status remains separate and open. A Lean proof does not
confirm an experimental claim.

## Next

- Add the `cm-heisenberg-dimer` chapter and composition edge.
- Add a CI check that the Python data and Lean package stay in sync.
- Keep Mathlib at one pinned version; do not rebuild it from source.
