# Correlation test results (sigma = 0.1, 500 log-spaced x in [1e5, 1e8])

Predictions C1 (rho > 0.9 on all spokes) and C2 (relRMS < 0.1 on all spokes) are in CORR_PREDICTIONS.md.

## Corrected reconstruction (prime powers + imprimitive term)
  rho = 1.000000 on all seven spokes.
  rms residual 3.7e-5 to 7.3e-5; relRMS 3e-8 to 8e-8.
  C1 PASS, C2 PASS.

## Reviewer script as written (primes only, no imprimitive term)
  rho = 0.9919 to 0.9999.   C1 PASS.
  rms residual about 171 on six spokes; relRMS 0.13 to 0.19 on six spokes. C2 FAIL.
  Spoke 19 relRMS 0.017 (passes). Residual is about 171 at x=1e8, roughly sqrt(x)/60.
  Cause: prime squares and higher prime powers p^k (k>=2) are missing from the
  arithmetic side, but they are part of the explicit-formula side.

## Corrected reconstruction without the imprimitive term
  rho = 1.000000. rms residual about 0.2; relRMS about 2e-4. C1 PASS, C2 PASS.
  So the imprimitive term is not needed to pass C2, but it accounts for the
  difference between 0.2 and about 5e-5 in the residual.

## What the tests show
  - Pearson rho is almost blind to this error. The buggy reviewer version has
    rho above 0.99 with relative RMS errors of 13-19%. C1 is a weak test.
  - The informative statistic is C2, the relative RMS. Use it as the primary criterion.
  - With the corrected arithmetic side, the reconstruction matches all 500 points
    to about 1e-4 absolute (about 1e-7 relative), at both 4 points and 500 points.

## Limits
  - Grid points share the same zero lists and the same character assembly as the
    four-point test, so they test the same implementation.
  - At sigma = 0.1 the zeros above gamma = 100 contribute about e^-25 times the
    overall scale, so truncation at 100 is negligible here.
  - This test checks an identity (the explicit formula) against arithmetic. It does
    not establish anything new about primes.
