# Statement audit — 2026-12-12

Scope: formal-statement mapping for all formal chapters in this release.

These are finite-dimensional matrix and operator audits, not bulk-boundary
correspondence or literature source reviews.

## cm-ssh

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-hamiltonian-hermitian` | real hoppings give a Hermitian four-site SSH matrix | `LoomSciPhys.ssh_hamiltonian_hermitian` | passed |
| `thm-ssh-chiral-symmetry` | `Gamma H Gamma = -H` | `LoomSciPhys.ssh_chiral_symmetry` | passed |
| `thm-ssh-spectrum-symmetric` | eigenpairs pair as `E -> -E` | `LoomSciPhys.ssh_spectrum_symmetric` | passed |
| `thm-ssh-zero-modes` | at `v = 0`, edges 0 and 3 are zero modes | `LoomSciPhys.ssh_zero_mode_left`, `LoomSciPhys.ssh_zero_mode_right` | passed |
| `thm-ssh-no-zero-modes` | for `v != 0`, the kernel is trivial | `LoomSciPhys.ssh_no_zero_mode` | passed |

## Boundary

- The chain has four sites and open boundary conditions.
- There is no Fock space, CAR, winding number, or thermodynamic limit.
- `v = 0` is the zero-mode limit for this chosen open chain; `w = 0` is not.
- Source review remains `pending`.

## cm-fock-car

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-fock-car-creation-annihilation` | creation–annihilation anticommutators | `LoomSciPhys.car_creation_annihilation` | passed |
| `thm-fock-car-creation-creation` | creation–creation anticommutators | `LoomSciPhys.car_creation_creation` | passed |
| `thm-fock-car-annihilation-annihilation` | annihilation–annihilation anticommutators | `LoomSciPhys.car_annihilation_annihilation` | passed |
| `thm-fock-vacuum` | both annihilators kill `|00>` | `LoomSciPhys.vacuum_annihilated` | passed |
| `thm-fock-number` | number operators are diagonal | `LoomSciPhys.number_operators` | passed |

### Boundary

- Two modes only, dimension four.
- The matrices are an explicit representation, not the abstract CAR algebra.
- No thermodynamic limit or second-quantized Hamiltonian is included.
- Source review remains `pending`.

## cm-fock-n

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-fock-n-dimension` | Fock dimension is `2^N` | `LoomSciPhys.fock_dimension_n` | passed |
| `thm-fock-n-car-creation-annihilation` | creation–annihilation CAR for arbitrary `N` | `LoomSciPhys.car_creation_annihilation_n` | passed |
| `thm-fock-n-car-creation-creation` | creation–creation CAR for arbitrary `N` | `LoomSciPhys.car_creation_creation_n` | passed |
| `thm-fock-n-car-annihilation-annihilation` | annihilation–annihilation CAR for arbitrary `N` | `LoomSciPhys.car_annihilation_annihilation_n` | passed |
| `thm-fock-n-vacuum` | every annihilator kills the vacuum | `LoomSciPhys.vacuum_annihilated_n` | passed |
| `thm-fock-n-number` | number operators are diagonal | `LoomSciPhys.number_operators_n` | passed |

### Boundary

- Arbitrary finite `N`, occupation basis `Finset (Fin N)`.
- The fermionic sign is explicit in the matrices.
- No thermodynamic limit, CAR C*-algebra, or second-quantized Hamiltonian.
- Source review remains `pending`.

## cm-ssh-second-quantized

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-fock-one-particle` | the one-particle sector is the SSH matrix | `LoomSciPhys.secondQuantized_oneParticle`, `LoomSciPhys.ssh_fock_one_particle` | passed |
| `thm-ssh-fock-zero-mode-left` | left edge Fock state is zero at `v = 0` | `LoomSciPhys.ssh_fock_zero_mode_left` | passed |
| `thm-ssh-fock-zero-mode-right` | right edge Fock state is zero at `v = 0` | `LoomSciPhys.ssh_fock_zero_mode_right` | passed |

### Boundary

- Four sites, four spinless fermionic modes, open boundary.
- The Hamiltonian is the non-interacting lift `∑ H_ij c_i† c_j`.
- Only the one-particle sector and edge zero modes are formalized.
- No full many-body spectrum, number-conservation theorem, interaction, or bulk-boundary construction.
- Source review remains `pending`.

## cm-ssh-many-body

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-fock-number-conservation` | total number commutes with `H_F` | `LoomSciPhys.secondQuantized_number_conservation`, `LoomSciPhys.ssh_fock_number_conservation` | passed |
| `thm-ssh-fock-hermitian` | `H_F` is Hermitian for real hoppings | `LoomSciPhys.secondQuantized_isHermitian`, `LoomSciPhys.ssh_fock_hermitian` | passed |

### Boundary

- Four sites, four spinless fermionic modes, open boundary.
- Non-interacting lift only.
- Hermiticity is stated for real `v` and `w`.
- No full many-body spectrum, many-body chiral operator, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chiral

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-fock-chiral-square` | the Fock chiral operator is an involution | `LoomSciPhys.ssh_fock_chiral_square` | passed |
| `thm-ssh-fock-chiral-symmetry` | chiral conjugation reverses the sign of `H_F` | `LoomSciPhys.fockChiral_secondQuantized`, `LoomSciPhys.ssh_fock_chiral_symmetry` | passed |
| `thm-ssh-fock-chiral-anticommute` | `U` anticommutes with `H_F` | `LoomSciPhys.ssh_fock_chiral_anticommute` | passed |
| `thm-ssh-fock-spectrum-symmetric` | eigenstates pair with energies `E` and `-E` | `LoomSciPhys.ssh_fock_spectrum_symmetric` | passed |
| `thm-ssh-fock-particle-hole` | antiunitary particle-hole conjugation reverses `H_F` | `LoomSciPhys.sshFockHamiltonian_real`, `LoomSciPhys.conjState_mulVec_of_real`, `LoomSciPhys.ssh_fock_particle_hole` | passed |

### Boundary

- Four sites, four spinless fermionic modes, open boundary.
- Chiral symmetry is unitary; particle-hole symmetry is antiunitary and assumes real hoppings.
- Only algebraic and spectral-pairing statements are formalized.
- No full many-body spectrum, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-spectrum

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-fock-number-sector` | `H_F` preserves every total-number eigenspace | `LoomSciPhys.secondQuantized_preserves_number_sector`, `LoomSciPhys.ssh_fock_preserves_number_sector` | passed |
| `thm-ssh-fock-vacuum-zero` | the Fock vacuum is a zero mode | `LoomSciPhys.secondQuantized_vacuum`, `LoomSciPhys.ssh_fock_vacuum_zero` | passed |
| `thm-ssh-fock-full-zero` | the fully occupied state is a zero mode | `LoomSciPhys.secondQuantized_full`, `LoomSciPhys.ssh_fock_full_zero` | passed |
| `thm-ssh-fock-sector-dimensions` | the `k`-particle sector has dimension `Nat.choose 4 k` | `LoomSciPhys.ssh_fock_sector_dimensions` | passed |

### Boundary

- Four sites, four spinless fermionic modes, open boundary.
- Number-sector invariance is expressed through the total number operator, not explicit block matrices.
- Vacuum and full-state zero modes are exact finite-dimensional identities.
- No full spectra of the four blocks, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-six

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-six-hamiltonian-hermitian` | six-site SSH matrix is Hermitian for real hoppings | `LoomSciPhys.sshSix_hamiltonian_hermitian` | passed |
| `thm-ssh-six-chiral-symmetry` | six-site chiral conjugation reverses `H_6` | `LoomSciPhys.sshSix_chiral_symmetry` | passed |
| `thm-ssh-six-fock-one-particle` | one-particle sector is the six-site matrix | `LoomSciPhys.sshSix_fock_one_particle` | passed |
| `thm-ssh-six-fock-zero-modes` | left/right edge Fock states are zero at `v = 0` | `LoomSciPhys.sshSix_fock_zero_modes` | passed |
| `thm-ssh-six-fock-number-conservation` | total number commutes with the six-site `H_F` | `LoomSciPhys.sshSix_fock_number_conservation` | passed |
| `thm-ssh-six-fock-hermitian` | six-site `H_F` is Hermitian for real hoppings | `LoomSciPhys.sshSix_fock_hermitian` | passed |
| `thm-ssh-six-fock-sector-dimensions` | six-mode sector dimension is `Nat.choose 6 k` | `LoomSciPhys.sshSix_fock_sector_dimensions` | passed |

### Boundary

- Six sites, six spinless fermionic modes, open boundary, hopping pattern `v,w,v,w,v`.
- Single-particle matrix, chiral symmetry, and non-interacting Fock lift only.
- Edge zero modes are one-particle statements.
- No full many-body spectrum, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-hamiltonian-hermitian` | unified chain is Hermitian for real hoppings | `LoomSciPhys.sshChain_hamiltonian_hermitian` | passed |
| `thm-ssh-chain-chiral-symmetry` | alternating chiral conjugation reverses the chain Hamiltonian | `LoomSciPhys.sshChain_chiral_symmetry` | passed |
| `thm-ssh-chain-zero-modes` | edge single-particle states are zero at `v = 0` | `LoomSciPhys.sshChain_zero_modes` | passed |
| `thm-ssh-chain-fock-one-particle` | one-particle sector is the unified chain matrix | `LoomSciPhys.sshChain_fock_one_particle` | passed |
| `thm-ssh-chain-fock-zero-modes` | edge Fock states are zero at `v = 0` | `LoomSciPhys.sshChain_fock_zero_modes` | passed |
| `thm-ssh-chain-fock-number-conservation` | total number commutes with the unified `H_F` | `LoomSciPhys.sshChain_fock_number_conservation` | passed |
| `thm-ssh-chain-fock-hermitian` | unified `H_F` is Hermitian for real hoppings | `LoomSciPhys.sshChain_fock_hermitian` | passed |
| `thm-ssh-chain-fock-sector-dimensions` | `k`-particle dimension is `Nat.choose (2M+2) k` | `LoomSciPhys.sshChain_fock_sector_dimensions` | passed |

### Boundary

- Unified even-length open chain with `2M+2` sites and hopping pattern `v,w,...,v`.
- Single-particle matrix and non-interacting Fock lift only.
- Edge zero modes are one-particle statements.
- No full many-body spectrum, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-chiral

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-fock-chiral-square` | unified Fock chiral operator is an involution | `LoomSciPhys.sshChain_fock_chiral_square` | passed |
| `thm-ssh-chain-fock-chiral-symmetry` | chiral conjugation reverses the unified `H_F` | `LoomSciPhys.fockChiral_secondQuantized`, `LoomSciPhys.sshChain_fock_chiral_symmetry` | passed |
| `thm-ssh-chain-fock-chiral-anticommute` | unified `U` anticommutes with `H_F` | `LoomSciPhys.sshChain_fock_chiral_anticommute` | passed |
| `thm-ssh-chain-fock-spectrum-symmetric` | unified eigenstates pair with energies `E` and `-E` | `LoomSciPhys.sshChain_fock_spectrum_symmetric` | passed |
| `thm-ssh-chain-fock-particle-hole` | antiunitary particle-hole conjugation reverses `H_F` | `LoomSciPhys.sshChainFockHamiltonian_real`, `LoomSciPhys.conjState_mulVec_of_real`, `LoomSciPhys.sshChain_fock_particle_hole` | passed |

### Boundary

- Unified even-length open chain with `2M+2` sites.
- Chiral symmetry is unitary; particle-hole symmetry is antiunitary and assumes real hoppings.
- Only algebraic and spectral-pairing statements are formalized.
- No full many-body spectrum, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-spectrum

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-fock-number-sector` | `H_F` preserves every total-number eigenspace | `LoomSciPhys.sshChain_fock_preserves_number_sector` | passed |
| `thm-ssh-chain-fock-vacuum-zero` | the vacuum is a zero mode | `LoomSciPhys.sshChain_fock_vacuum_zero` | passed |
| `thm-ssh-chain-fock-full-zero` | the fully occupied state is a zero mode | `LoomSciPhys.sshChain_fock_full_zero` | passed |
| `thm-ssh-chain-fock-edge-subspace-zero` | edge-supported basis states are zero at `v = 0` | `LoomSciPhys.sshChain_fock_edge_subspace_zero` | passed |
| `thm-ssh-chain-fock-edge-zero-modes` | four edge-supported basis states are zero modes | `LoomSciPhys.sshChain_fock_edge_zero_modes` | passed |

### Boundary

- Unified even-length open chain with `2M+2` sites.
- Number-sector preservation and zero-mode statements only.
- The edge subspace is the four-dimensional span of `|∅>`, `|{0}>`, `|{2M+1}>`, `|{0,2M+1}>`.
- No full block spectra, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-zero-modes

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-one-particle-zero-modes-are-edge` | every single-particle zero mode vanishes on non-edge sites | `LoomSciPhys.sshChain_one_particle_zero_modes_are_edge` | passed |
| `thm-ssh-chain-fock-one-particle-zero-modes-are-edge` | every one-particle Fock zero mode vanishes on non-edge sites | `LoomSciPhys.sshChain_fock_one_particle_zero_modes_are_edge` | passed |

### Boundary

- Unified even-length open chain with `2M+2` sites and `v = 0`, `w ≠ 0`.
- Only the one-particle zero-mode space is characterized.
- Combined with the two edge zero modes, this gives an exact two-dimensional space.
- No nonzero dimer eigenvalues, full many-body spectrum, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-dimer-spectrum

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-dimer-plus` | symmetric dimer vector has eigenvalue `w` | `LoomSciPhys.sshChain_dimer_plus_eigen` | passed |
| `thm-ssh-chain-dimer-minus` | antisymmetric dimer vector has eigenvalue `-w` | `LoomSciPhys.sshChain_dimer_minus_eigen` | passed |

### Boundary

- Unified even-length open chain with `v = 0`.
- Only the single-particle dimer eigenpairs are formalized.
- Combined with the two edge zero modes, the `v = 0` single-particle spectrum is two zeros plus `M` pairs of `±w`.
- No many-body spectrum, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-fock-dimer

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-fock-dimer-plus` | Fock symmetric dimer state has energy `w` | `LoomSciPhys.sshChain_fock_dimer_plus_eigen` | passed |
| `thm-ssh-chain-fock-dimer-minus` | Fock antisymmetric dimer state has energy `-w` | `LoomSciPhys.sshChain_fock_dimer_minus_eigen` | passed |

### Boundary

- Unified even-length open chain with `v = 0`.
- Only the one-particle part of the local dimer Fock block is formalized.
- The local block has physical eigenvalues `0,w,-w,0`; only `±w` are proved here.
- No full tensor-product decomposition, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-fock-dimer-block

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-fock-dimer-full-zero` | fully occupied dimer state is a zero mode | `LoomSciPhys.sshChain_fock_dimer_full_zero` | passed |

### Boundary

- Unified even-length open chain with `v = 0`.
- Only the local two-particle dimer zero mode is added.
- Together with the one-particle dimer modes, the local Fock block spectrum is `0,w,-w,0`.
- No global tensor-product decomposition, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-global-zero

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-fock-dimer-closed-zero` | every dimer-closed occupation state is a zero mode | `LoomSciPhys.sshChain_fock_dimer_closed_zero` | passed |

### Boundary

- Unified even-length open chain with `v = 0`.
- The theorem covers the global `2^(M+2)` zero-energy tensor-product family.
- It does not assert that this is the entire zero-mode space.
- No full `±w` tensor decomposition, interaction, or thermodynamic limit.
- Source review remains `pending`.

## cm-ssh-chain-local-block

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-fock-dimer-block-spectrum` | the local dimer Fock block has spectrum `0,w,-w,0` | `LoomSciPhys.sshChain_fock_dimer_block_spectrum` | passed |

### Boundary

- Unified even-length open chain with `v = 0`.
- The local four-state dimer block is complete.
- Global zero-energy tensor family is handled separately in `cm-ssh-chain-global-zero`.
- Full `±w` cross-dimer tensor decomposition remains future work.
- Source review remains `pending`.

## cm-ssh-chain-decomposition

| theorem_id | English claim | Lean declarations | result |
|---|---|---|---|
| `thm-ssh-chain-hamiltonian-v0-decomposition` | `H(0,w)` is the sum of local dimer matrices | `LoomSciPhys.sshChain_hamiltonian_v0_decomp` | passed |
| `thm-ssh-chain-fock-hamiltonian-v0-decomposition` | `H_F(0,w)` is the sum of local dimer Fock lifts | `LoomSciPhys.sshChain_fock_hamiltonian_v0_decomp` | passed |

### Boundary

- Unified even-length open chain with `v = 0`.
- Operator-level decomposition only.
- Global product states and energy additivity are not yet formalized.
- No full `±w` tensor decomposition, interaction, or thermodynamic limit.
- Source review remains `pending`.
