# Phase 2a self-check — Lean toolchain

Date: 2026-12-10  
Scope: elan + Lean 4.12 + empty LoomSciPhys package

## Environment

```text
elan: 4.5.0
Lean: 4.12.0 (arm64-apple-darwin23.6.0)
Lake: 5.0.0-dc25334
Toolchain dir: ~/.elan/toolchains/leanprover--lean4---v4.12.0
```

The official `releases.lean-lang.org` download timed out. The Lean 4.12.0
aarch64 archive was downloaded from the GitHub release and installed as the
elan toolchain `leanprover/lean4:v4.12.0`.

## Package

```text
lean/
  lean-toolchain
  lakefile.lean
  lake-manifest.json
  LoomSciPhys.lean
  LoomSciPhys/Spin.lean
```

`Spin.lean` currently contains only `spin_toolchain_smoke : True`.

## Checks

```bash
cd lean
~/.elan/bin/lean --version
~/.elan/bin/lake --version
~/.elan/bin/lake build
```

Result:

```text
Lean 4.12.0
Lake 5.0.0
Build completed successfully.
```

`.lake` size: about 80 KB. No Mathlib.

## Next

Phase 2b: add Mathlib, run `lake exe cache get`, then replace the smoke test
with spin definitions and audited statements.

Do not mark any theorem `proved` until the Lean kernel accepts it.
