# LoomSci Formal — canonical notation v0.1.3

Version: 0.1.3
Status: active
Last updated: 2026-12-14

This is a human-readable snapshot of `library/notation/mother/versions/v0.1.3.json`.
The JSON registry is authoritative for machine checks.

## Core finite-system and Fock symbols

| Symbol ID | LaTeX | Meaning | Kind | Dimension |
|---|---|---|---|---|
| `mode_or_site_count` | `N` | number of single-particle modes or lattice sites | parameter | dimensionless |
| `particle_number_operator` | `\hat N` | total particle-number operator | operator | dimensionless |
| `dimers` | `M` | number of dimers in the unified even chain | parameter | dimensionless |
| `hamiltonian` | `H` | Hamiltonian in the stated model | operator | energy |
| `fock_hamiltonian` | `H_F` | Fock-space lift of the single-particle Hamiltonian | operator | energy |
| `annihilation` | `c_i` | fermionic annihilation operator | operator | dimensionless |
| `creation` | `c_i^\dagger` | fermionic creation operator | operator | dimensionless |
| `occupation` | `n_i` | mode occupation operator | operator | dimensionless |
| `particle_sector` | `k` | particle-number sector label | parameter | dimensionless |
| `chiral_operator` | `\Gamma` | single-particle chiral involution | operator | dimensionless |
| `fock_chiral_involution` | `U` | Fock-space chiral involution | operator | dimensionless |
| `particle_hole_map` | `C` | antiunitary particle-hole map | operator | dimensionless |
| `vacuum_state` | `\lvert\varnothing\rangle` | Fock vacuum | state | — |
| `full_state` | `\lvert\mathrm{full}\rangle` | fully occupied state | state | — |

For the unified even-length SSH chain, `N = 2M + 2` sites and the hopping
pattern is `v, w, v, w, ..., v`.

## SSH and magnetic symbols

| Symbol ID | LaTeX | Meaning | Kind | Dimension |
|---|---|---|---|---|
| `ssh_hopping_outer` | `v` | outer SSH hopping | parameter | energy |
| `ssh_hopping_dimer` | `w` | intra-dimer SSH hopping | parameter | energy |
| `spin_operator` | `S_i^\alpha` | spin operator component | operator | action (dimensionless with `\hbar=1`) |
| `exchange_coupling` | `J` | exchange coupling | parameter | energy |
| `domain_wall_width` | `\delta` | conventional domain-wall width | parameter | length |
| `domain_wall_length` | `\Delta` | `\sqrt{A/K}` length scale | parameter | length |
| `exchange_stiffness` | `A` | micromagnetic exchange stiffness | parameter | energy / length |
| `anisotropy` | `K` | easy-axis anisotropy density | parameter | energy / length^3 |

## R1 fusion additions (arXiv:2608.11021)

| Symbol ID | LaTeX | Meaning | Kind | Dimension |
|---|---|---|---|---|
| `unit_cell_count` | `N_c` | number of unit cells in an odd `2N_c+1` chain | parameter | dimensionless |
| `unit_cell_index` | `r` | unit-cell index | index | dimensionless |
| `effective_mass` | `m_{\mathrm{eff}}` | effective Dirac mass profile `v-w` | field | energy |
| `zero_mode_extension` | `\xi` | zero-mode spatial extension in unit cells | parameter | dimensionless (cell units) |
| `lattice_spacing` | `a` | lattice spacing | parameter | length |
| `mass_vanishing_order` | `q` | order of first nonvanishing mass derivative | parameter | dimensionless |

`v` and `w` are broadened to allow constant or cell-dependent hopping
profiles; uniform formulas remain the constant case.

## R2a fusion additions (arXiv:2612.09703)

| Symbol ID | LaTeX | Meaning | Kind | Dimension |
|---|---|---|---|---|
| `kitaev_exchange` | `K_{\mathrm{K}}` | Kitaev bond-directional exchange | parameter | energy |
| `offdiag_exchange_gamma` | `\Gamma_{\mathrm{od}}` | symmetric off-diagonal exchange | parameter | energy |
| `offdiag_exchange_gamma_prime` | `\Gamma'_{\mathrm{od}}` | second off-diagonal exchange | parameter | energy |
| `zeeman_energy` | `h_{\mathrm{Z}}` | Zeeman energy scale | parameter | energy |
| `exchange_energy_scale` | `E_0` | exchange normalization scale | parameter | energy |
| `crystal_momentum` | `\mathbf{k}` | crystal momentum vector | index | dimensionless |
| `chern_number` | `\mathcal{C}_n` | Chern number of band `n` | parameter | dimensionless |
| `temperature` | `T` | temperature (provisional; R2a does not compute transport) | parameter | Kelvin |

The fusion is additive. Existing `K` (easy-axis anisotropy density),
`\Gamma` (single-particle chiral operator), `C` (antiunitary particle-hole
map), `k` (particle-number sector label), and all other legacy symbols keep
their meanings. `T` is a new provisional temperature symbol. The R2a reader
page uses the domain-subscripted symbols; no legacy chapter formula was
renamed.

## R3a fusion additions (arXiv:2611.37172)

| Symbol ID | LaTeX | Meaning | Kind | Dimension |
|---|---|---|---|---|
| `floquet_unitary` | `U_F` | Floquet time-evolution unitary | operator | dimensionless |
| `drive_period` | `T_{\mathrm{drive}}` | drive period | parameter | time |
| `sector_dimension` | `D` | symmetry-sector Hilbert-space dimension | parameter | dimensionless |
| `chiral_imbalance` | `\nu_0, \nu_\pi` | chiral imbalance at quasienergy 0 / pi | parameter | dimensionless |
| `half_period_unitary` | `W` | half-period unitary with symmetry (provisional) | operator | dimensionless |

The fusion is additive. Existing `U` (Fock chiral involution), `C`
(particle-hole map), `P`, `L`, and `T` (temperature) keep their meanings.
`U_F`, `T_drive`, `D`, `nu_0/nu_pi` are used on the R3a page; `W` remains
provisional because the bounded R3a target does not evaluate the half-period
unitary.

## Conventions

- Theoretical chapters use `\hbar = 1` unless stated otherwise.
- A lattice spacing `a` is a length parameter; `a = 1` is an explicit
  convention, not a dimensionless universe.
- SI magnetic chapters retain SI units and show them on every numerical value.
- Dimension vectors are stored in the JSON registry; the table above is a
  readable summary.

## Migration from the M0 audit

The M0 audit found a collision: `N` was used both for the number of sites/modes
and for the total particle-number operator. The canonical decision is:

- `N` = number of sites/modes;
- `\hat N` = total particle-number operator.

Existing chapter text and translations are migrated accordingly. The old
operator usage is recorded as a deprecated alias in the event log, not silently
reinterpreted.
