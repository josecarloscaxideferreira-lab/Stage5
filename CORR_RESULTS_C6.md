# C6 result and the residual-floor diagnosis

## C6 (sigma = 0.05, zeros extended to height 180): FAIL
Prediction: relRMS drops by >= 50x relative to height 150 (relRMS 2.6e-7 to 7.2e-7).
Measured (500 points, same grid as before):
  spoke | relRMS h=150 | relRMS h=180 | drop
    7   | 6.7e-07      | 5.2e-08      | 13x
   11   | 7.2e-07      | 8.7e-08      | 8x
   13   | 2.6e-07      | 5.1e-08      | 5x
   17   | 5.8e-07      | 6.1e-08      | 10x
   19   | 4.0e-07      | 4.5e-08      | 9x
   23   | 2.8e-07      | 3.3e-08      | 8x
   29   | 4.3e-07      | 4.6e-08      | 9x
Drop of 5-13x, not >= 50x. rho = 1.000000 throughout.
Predicted tail beyond 180 was about 2e-6 absolute at x=1e8; measured residual is about 4e-5.

Zero-list sanity at height 180: counts 99, 113, 145, 114, 113, 145, 145 against
Riemann-von Mangoldt estimates 98.9, 113.6, 145.0, 113.6, 113.6, 145.0, 145.0.
Smallest spacings 0.098 or larger. No sign of missing zeros.

## Diagnosis of the floor
1. Round-off in the arithmetic sums is ruled out: sequential (bincount) and pairwise
   (np.sum) summation agree to all printed digits.
2. The residual grows with x, roughly in step with the signal (rms about 2e-6 at
   x ~ 1e5, about 1e-4 at x ~ 1e8). Its relative size is roughly constant, about 5e-8.
3. A normalization error would appear as a regression slope different from 1.
   Fitted slopes are 1 - (5.6, 13.5, 7.1) x 10^-9 for spokes 7, 13, 23, so the
   constants are not the cause.
4. Stored zero ordinates differ from 30-digit refinements by up to 4.8e-9, across
   all seven sequences. The sensitivity estimate is about 0.5 |c| |w(gamma)| sqrt(x)
   log(x) delta. At gamma ~ 50, sigma = 0.05, x = 1e8, delta = 5e-9 gives roughly
   1-2e-5 per zero, and summed over zeros gives about 1e-5 to 1e-4. That matches
   the observed floor.
So the floor is most likely a precision limit in the stored zero ordinates, not
truncation and not the constants. The same ordinate precision also limits the
sigma = 0.1 result (relRMS 3e-8 to 8e-8).

## Consequences for the paper
- Relative RMS values reported so far (about 1e-7) are limited by ordinate precision
  of about 5e-9, not by the method. Re-refining all zeros to 30 digits is the fix,
  and it should lower the floor by roughly the same factor.
- At height 180 the sigma = 0.05 relRMS (3e-8 to 9e-8) is already within a factor
  of 2 of the sigma = 0.1 value (3e-8 to 8e-8). The earlier C4 criterion would pass at
  height 180, but C4 was pre-registered at height 150, so that is a post hoc reading.
- C6 as pre-registered failed. Its tail estimate was wrong, and the floor it measures
  is set by ordinate precision.

## Not done
- Re-refinement of all stored zeros to 30 digits (about 500 zeros across seven
  sequences; roughly 10 minutes of compute). Prediction for that run: relRMS falls by
  at least 5x at both sigma = 0.1 and sigma = 0.05 at height 180.
- PARI cross-check (PARI not available in this sandbox; compare_pari.py is ready).
