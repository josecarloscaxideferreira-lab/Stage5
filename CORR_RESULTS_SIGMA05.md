# sigma = 0.05 results against C3-C5 (predictions in CORR_PREDICTIONS_SIGMA05.md)

Setup: 500 log-spaced x in [1e5, 1e8]; primes and prime powers to 1.8e8; zeros to 150;
Gauss-Legendre 6000 nodes (converged to 1e-15 vs 3000 nodes at gamma=60 and 150).

## Full assembly (prime powers + imprimitive term), zeros to 150
spoke | rho      | rms residual | std(arith) | relRMS
  7   | 1.000000 | 4.93e-04     | 739.9      | 6.7e-07
 11   | 1.000000 | 4.89e-04     | 677.7      | 7.2e-07
 13   | 1.000000 | 2.12e-04     | 829.9      | 2.6e-07
 17   | 1.000000 | 4.65e-04     | 806.5      | 5.8e-07
 19   | 1.000000 | 3.75e-04     | 943.7      | 4.0e-07
 23   | 1.000000 | 2.68e-04     | 970.3      | 2.8e-07
 29   | 1.000000 | 3.52e-04     | 826.0      | 4.3e-07

## Verdicts
C3 (relRMS < 0.1 and rho > 0.9 on every spoke): PASS.
   Worst relRMS is 7.2e-7, against a bound of 0.1.

C4 (sigma=0.05 relRMS within factor 2 of sigma=0.1): FAIL.
   The ratio is 5 to 13 per spoke (sigma=0.1 relRMS 3e-8 to 8e-8).
   Diagnosis: truncation at gamma = 150. Evidence:
   - Truncating at 120 instead of 150 raises the rms residual from about 4e-4 to
     0.05-0.07, a factor of about 100 (per-spoke relRMS 5e-5 to 1e-4).
   - Expected tail: a zero at height gamma contributes about (1/2)|w(gamma)| sqrt(x)
     to the residual. At gamma=150, |w| = 6.9e-8, giving about 3.5e-4 per zero at
     x = 1e8. Summing the tail gives about 1e-3 at x = 1e8, the same order as the
     observed residual. At gamma=120 the same estimate gives about 0.05-0.2, also
     consistent with the observed 0.05-0.07.
   - Zeros in gamma in [30, 80] are not implicated. A missed or mis-located zero
     there would contribute about 50-250 at x = 1e8, far above the observed 4e-4.
   The prediction assumed truncation at 150 was negligible for sigma = 0.05. It is not.
   The factor-2 criterion is also fragile: both values are about 1e-7 and vary
   by a factor of 2 with the grid and quadrature.

C5 (imprimitive term omitted at sigma = 0.05 gives relRMS >= 1e-3): FAIL.
   Omitted-term relRMS is 1.6e-4 to 2.5e-4, below 1e-3. The rms residual is
   0.12-0.20, against 0.17-0.28 at sigma = 0.1. That ratio is about 0.7, close to
   1/sqrt(2), which is what the sqrt(sigma) scaling predicts.
   The stated reason for C5 was wrong: the narrower Gaussian suppresses the
   imprimitive term more, not less. The prediction is evaluated as written.

## What is established
- At sigma = 0.05, C3 holds at 500 points: the reconstruction matches to relRMS
  about 7e-7 with zeros to 150.
- The residual at sigma = 0.05 is consistent with truncation of the zero sum at
  height 150, not with a defect in the zeros up to about 100.
- The imprimitive term scales as expected in sigma (sqrt(sigma)), and is still not
  needed for C2 at either width. It is needed for the 1e-4 absolute agreement.

## Next step (not run)
Extend the zero lists to height about 180 and rerun. Prediction C6: with zeros to
180, sigma = 0.05 relRMS falls below 1e-7 on every spoke, and the residual drops
by about 100 times, the same factor seen between heights 120 and 150.
Cost: about 30 extra units of height for seven sequences, roughly 20 minutes
of compute in several calls.
