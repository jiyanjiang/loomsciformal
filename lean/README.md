# LoomSciPhys

Lean 4 package for LoomSci Formal.

```text
Toolchain: Lean 4.12.0
Package: loomsci-phys
Library: LoomSciPhys
```

## Build

```bash
cd lean
~/.elan/bin/lake build
```

The current `Spin.lean` contains only a toolchain smoke test. Physics
definitions and statements are added in Phase 2b after Mathlib is staged.

Do not build Mathlib from source. Use `lake exe cache get` in Phase 2b.
