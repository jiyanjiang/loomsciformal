import Lake
open Lake DSL

package «loomsci-phys» where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.12.0"

@[default_target]
lean_lib LoomSciPhys where
  roots := #[`LoomSciPhys]
