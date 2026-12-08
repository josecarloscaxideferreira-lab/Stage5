# Final results: zero-ordinate precision and the residual floor

## C6 (sigma = 0.05, height 180, stored zeros): FAIL
Predicted drop >= 50x from height 150; measured 5-13x. The tail estimate beyond 180 was wrong.

## Cause of the floor (measured)
- Zeros above 106: stored ordinates agree with 30-digit refinement to 2.8e-14
  (35 sampled zeros). Accurate.
- Zeros at or below 106: stored ordinates off by up to 4.6e-9 (21 sampled zeros). Not accurate enough.
- Using refined zeros <= 106 (zeros_full_refined.json) with stored zeros above 106:
  sigma = 0.05, height 180: rms residual 1.5e-6 to 2.2e-6 (was 3.2e-5 to 5.9e-5);
  relRMS 2.1e-9 to 2.7e-9 (was 3e-8 to 9e-8).
  Pre-registered P-R1 (drop >= 3x): PASS. P-R2 (relRMS < 1e-8): PASS.

## Corrected numbers for the paper
- sigma = 0.1, zeros <= 100 refined: relRMS 6e-10 to 2e-9, rho = 1.000000 (500 points, x in [1e5, 1e8]).
  Earlier 3e-8 to 8e-8 was limited by ordinate precision.
- sigma = 0.05, zeros to 180 with refined low zeros: relRMS 2e-9 to 3e-9.
- sigma = 0.05, zeros to 150 (unrefined or refined): relRMS 3e-7 to 7e-7, limited by
  truncation at 150. The 120-vs-150 contrast (about 100x) confirms this.
- Remove "relative RMS about 1e-3" (not a measured quantity) and "about 1e-7" (superseded).

## Reconciliation with the other session's NEWTON_RESULTS.md
- Its sigma = 0.1 refined numbers reproduce here (relRMS 6e-10 to 2e-9). Confirmed.
- Its sigma = 0.05 result (refinement leaves the h=150 residual unchanged) is correct:
  at height 150 the truncation error (about 4e-4 absolute) hides the ordinate
  contribution (about 1e-5). Its sentence that zero error matters less at sigma = 0.05
  is wrong: |w(gamma)| is about 27x larger at sigma = 0.05 than at 0.1 for gamma about 50.

## Mistakes made in this session, corrected
- The first mixed zero list double-counted zeros between 106 and 150 (the refined file
  runs to 150). Caught by the count check (128 vs 99) and rebuilt.
- The C6 tail estimate was off by about 50x.

## Still open
- PARI cross-check (not available here; compare_pari.py is ready).
- Completeness: zero counts match Riemann-von Mangoldt to within 0.6; a true completeness
  check by argument principle has not been run.
- Independence: all zeros were refined with mpmath (Hurwitz-based), so the zeros and the
  Mellin/character evaluation share one implementation.
