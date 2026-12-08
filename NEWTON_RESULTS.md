# Zero-ordinate precision and effect on the reconstruction

## Zero precision (measured, not assumed)
- Stored ordinates for zeros <= 106 were off by up to 5e-9 (rms about 3e-9), not the 1e-12 previously claimed.
- Newton refinement on L(1/2+it, chi) (Hurwitz-zeta evaluation, mp.dps=30) moves them by up to 5e-9.
  After refinement |L| at each root is about 1e-30.
- Zeros above 106 (from extend_zeros.py) were already accurate: implied error |L|/|L'| about 1e-14.
- The Hurwitz evaluation is not fully independent of mpmath: mpmath.dirichlet is itself a Hurwitz sum.

## Pipeline check
- Scan + bisection reproduces mpmath.zetazero on the first 20 zeros of zeta to 1.4e-14.

## Effect on sigma = 0.1 (zeros to 100)
  stored zeros:    rms residual 3.7e-5 to 7.3e-5,  relRMS 3e-8 to 8e-8
  refined zeros:   rms residual 7e-7 to 1.8e-6,    relRMS 6e-10 to 2e-9
  rho = 1.000000 in both. Prediction P-N1 (at least 3x drop): PASS, by 20-100x.
  Prediction P-N2 (zero error is not the main contributor): FAIL.
  The earlier 1e-7 agreement was limited by the stored zero ordinates.

## Effect on sigma = 0.05 (zeros to 150, refined <= 106)
  rms residual 2.1e-4 to 4.9e-4 (unchanged), relRMS 2.5e-7 to 7.2e-7.
  Prediction P-N3 (at least 3x drop): FAIL. The residual is truncation-limited,
  as the earlier C4 diagnosis said. Zero error contributes about |w| times 5e-9
  per zero, which is smaller at sigma = 0.05 than at 0.1.

## Corrected statements for the paper
- sigma = 0.1: relative RMS about 1e-9 with refined zeros (not 1e-7).
- sigma = 0.05: relative RMS 3e-7 to 7e-7, truncation-limited at height 150.
  The earlier "about 1e-3" wording is wrong; 1e-3 is not a measured quantity.
- Zero ordinates: accurate to about 5e-9 before refinement and about 1e-14 after.
- Remaining gap: the zero counts and sign-change criterion for complex characters
  are checked only against Riemann-von Mangoldt counts; a true completeness check
  would count zeros by the argument principle.
