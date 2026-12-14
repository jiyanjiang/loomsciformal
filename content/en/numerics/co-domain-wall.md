## What we computed

We relaxed a 180-degree Bloch wall in a one-dimensional exchange plus easy-axis anisotropy model using the SI material parameters reported for HCP Co. The exchange stiffness is direction dependent. We treat the in-plane (`xy`) and c-axis (`z`) values as separate 1D cases, with the same anisotropy density `K = 0.53e6 J/m3`.

## Why it matters

The reduced-unit N3.1 benchmark demonstrated that the LLG kernel can recover a wall of width `Delta = 1`. N3.2 asks whether the same kernel survives a material-specific rescaling. For a Bloch wall the analytic relations are

`Delta = sqrt(A/K)`, `delta = pi Delta`, `sigma = 4 sqrt(AK)`.

The target is Table II of Moreno et al. (2016), which lists zero-temperature HCP Co domain-wall widths for three ab initio parameter sets. This is a paper-table reproduction of an analytic relation, not a full atomistic simulation.

## How to read the figure

Red open squares are the literature values: the six Table II entries for three parameter sets and two directions. Blue filled circles are this work: the N3.1 LLG kernel rescaled to SI units. "SI LLG" is not a separate code or solver; it is the same 1D RK4 kernel after applying `Delta = sqrt(A/K)`. Under each label, `paper` is the published value and `ours` is the computed value. The markers are offset horizontally only so both remain visible; the vertical position is the width in nanometres.

## What was checked

- the six Table II widths at `T = 0 K`;
- the analytic Bloch relation `delta = pi sqrt(A/K)`;
- the analytic `tanh` profile;
- mesh refinement at `N = 64, 128, 256` for the Turek `xy` case;
- time-step refinement at `N = 128`;
- fixed boundary spins, output hashes, and run manifest.

## What this does not claim

This is a one-dimensional continuum model. It does not include demagnetization, saturation magnetization, finite temperature, a device geometry, or a full micromagnetic/atomistic reproduction. The paper table is used as a target through its analytic Bloch-wall relation. Numerical agreement is not a Lean proof. The target source is reviewed by Agent Alice; background references are metadata-audited.

## Code and reproduction

The code is under `numerics/co_domain_wall/`. It reuses the N3.1 RK4 kernel and applies the SI length and energy scales. The exact command and the content-addressed run outputs are shown on the page.
