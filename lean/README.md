# LoomSciPhys

Lean 4 package for LoomSci Formal.

```text
Toolchain: Lean 4.12.0
Mathlib:   v4.12.0
Package:   loomsci-phys
Library:   LoomSciPhys
```

## Build

```bash
cd lean
~/.elan/bin/lake build
```

Mathlib is already staged and cached. Do not build Mathlib from source.

`LoomSciPhys/Spin.lean` contains:

- spin-1/2 state space, Pauli matrices, spin operators, ladder operators;
- kernel-checked Pauli algebra and spin commutators;
- `S^2 = 3/4` and the `S_z` spectrum;
- two-spin singlet/triplet definitions and spectrum checks.

`LoomSciPhys/HeisenbergDimer.lean` contains:

- `twoSpinDot` and `dimerHamiltonian`;
- singlet and triplet energies;
- the singlet-triplet gap.
