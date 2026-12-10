# Statement audit — 2026-12-10

Scope: formal-statement mapping between the English chapter claims and the
Lean declarations. This is **not** a literature source review.

## Method

For each theorem ID:

1. read the English statement and assumptions in the chapter;
2. read the Lean declaration and its statement;
3. check that the Lean statement expresses the same finite-dimensional claim;
4. record the declaration name(s);
5. run `lake build` and `#print axioms`.

Source review remains separate:

```text
source_review_status: pending
```

## cm-spin

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-pauli-algebra` | Pauli product relation with epsilon tensor | `LoomSciPhys.pauli_algebra` | passed |
| `thm-spin-commutation` | `[S_i, S_j] = i ε_ijk S_k` | `LoomSciPhys.spin_commutation` | passed |
| `thm-casimir-spin-half` | `S² = 3/4 I` on `C²` | `LoomSciPhys.casimir_spin_half` | passed |
| `thm-sz-spectrum` | `S_z` eigenvalues `±1/2` | `LoomSciPhys.sz_up`, `LoomSciPhys.sz_down` | passed |
| `thm-ladder-spin-half` | four ladder actions on `|up>`,`|down>` | `LoomSciPhys.ladder_plus_down`, `ladder_plus_up`, `ladder_minus_up`, `ladder_minus_down` | passed |
| `thm-two-spin-singlet-triplet` | singlet `S²=0`; triplet `S²=2`; `S_z` values | eight `LoomSciPhys.two_spin_*` declarations | passed |

## cm-heisenberg-dimer

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-dimer-singlet-energy` | singlet energy `-3J/4` | `LoomSciPhys.dimer_singlet_energy` | passed |
| `thm-dimer-triplet-energy` | triplet energy `+J/4` | `LoomSciPhys.dimer_triplet0_energy`, `dimer_triplet_plus_energy`, `dimer_triplet_minus_energy` | passed |
| `thm-dimer-gap` | gap `J` | `LoomSciPhys.dimer_energy_gap` | passed |

## Axiom audit

All mapped declarations depend only on:

```text
propext
Classical.choice
Quot.sound
```

No `sorryAx`, `admit`, or `native_decide` is used.

## Boundary

- This audit checks statement mapping, not the physical interpretation.
- It does not replace source review.
- It does not establish numerical or experimental evidence.
- `formal_status: proved` means the Lean kernel accepted the formal statement.
- `evidence_status: open` remains unchanged.
