## Reproduction brief (R4a-1 checkpoint)

**Core claim.** For the periodic even-length spin-1 Kitaev chain with
alternating x/y exchange (Jx=Jy), enumerating all 2^L bond-charge sectors for
L=4,6,8,10,12,14,16 gives total chiral index sum_w |Delta_w| =
(2^(L+1)+1)/3 = J_{L+1}; sector dimensions sum to 3^L and max |Delta_w|=2.

**What was reproduced.** `numerics/spin1_kitaev/` uses the 3x3 transfer
matrices T(+/-) and chiral parity D=diag(1,1,-1) to enumerate every bond-charge
sector, compute D(w) and Delta_w, sum |Delta_w|, and compare to the Jacobsthal
number. The L=8 sector-resolved table has 256 sectors with histogram
|Delta| = 0:128, 1:85, 2:43 and total 171.

**Scope boundary.** This R4a-1 checkpoint does not claim weak-disorder sparse
ED saturation, residual-symmetry resolution, analytic antipodal zero-mode
construction, scars/FSA dynamics, or a thermodynamic-limit proof. It is an
exact finite combinatorial check, not physical confirmation.
