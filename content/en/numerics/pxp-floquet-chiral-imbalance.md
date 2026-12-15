## Reproduction brief (partial R3a)

**Core claim.* For the periodic PXP chain at L=32, lambda=1, omega_D=0.1 in
the symmetry sector k1=0, I=+1, the constrained sector dimension is D=77436,
the chiral imbalances are nu0=342 and nu_pi=0, and the circular BDI
saddle-point gap is theta0^BDI=0.008807. The paper-reported observed smallest
positive quasienergy gap theta0^data=0.008952 was not independently resolved in
this R3a partial run.

**Why it matters.** It is a finite Floquet many-body benchmark with exact
symmetry-sector integers plus a closed-form BDI edge scale. The numerical
observed gap requires the dense chiral-block edge spectrum and is left open.

**What was reproduced.** `numerics/pxp_floquet/` builds the constrained
no-adjacent-up-spin Hilbert space, projects onto translation k1=0 and inversion
I=+1 to obtain D=77436 and nu0=342, checks Hermiticity of the sparse sector
Hamiltonian, and evaluates the closed-form theta0^BDI. The matrix-free
Lanczos approach to theta0^data did not converge within the local resource
bound and no numerical value is claimed.

**Reliability.** Exact counts D,nu0 match the paper; theta0^BDI differs from
the rounded paper target by 4.15e-7; Hermiticity residual is 0. The observed
gap remains an open numerical target, not a reproduced value.

**Library decision.** K1 cards moved the gate from `defer_for_base` to
`footnote` candidate. R3a is recorded as `reproduction_status: partial`; no
physical confirmation is implied and `evidence_status` remains `open`.
