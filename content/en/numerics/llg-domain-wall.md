## What we computed

We relaxed a 180-degree magnetic domain wall in a one-dimensional reduced-unit Landau-Lifshitz-Gilbert model. The energy contains exchange and easy-axis anisotropy only. Demagnetization, finite temperature, and SI material parameters are excluded.

## Why it matters

For this reduced model the analytic wall is known: `m_z = tanh((x-x0)/Delta)` with `Delta = 1`, and the energy per area is `sigma = 4`. A micromagnetic solver that cannot recover this wall is not ready for a real material or a paper figure. This is the smallest useful LLG calibration test.

## How to read the figure

The left panel compares the relaxed `m_z` profile at `N = 128` with the analytic `tanh` wall. The right panel shows the maximum width/energy error as the mesh is refined. The error should decrease with `N`.

## What was checked

- wall width against `Delta = 1`;
- energy per area against `sigma = 4`;
- profile deviation from the analytic wall;
- mesh refinement at `N = 64, 128, 256`;
- time-step refinement at `N = 128`;
- fixed boundary spins and output hashes.

## What this does not claim

This is a one-dimensional reduced-unit benchmark. It does not include demagnetization, a real material, a device geometry, thermal noise, or a paper reproduction. It is not a Lean theorem and not a physical confirmation.

## Code and reproduction

The code is under `numerics/llg_domain_wall/`. The run manifest records the RK4 settings, mesh, damping, reduced units, validation, and output hashes. The exact command is shown in the page.
