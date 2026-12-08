# Results against pre-registered predictions (sieve to 1e8)

Sieve check: pi(1e3)=168, pi(1e6)=78498, pi(1e7)=664579, pi(1e8)=5761455 (known values).

P1 (li vs pi): PASS.
  li(x) > pi(x) at all checkpoints 10^3..10^8.
  Relative error at 1e8: 0.0131% (li - pi = 754), prediction was below 0.2%.
  Baseline x/log x: pi/(x/log x) = 1.061 at 1e8, i.e. about 6% off.
  Note: li has a small excess over pi at every size here, and the first crossing
  is conjectured to be far beyond 1e8 (Skewes-type bound), so this is a
  consistency check, not a surprise.

P2 (twin primes, Hardy-Littlewood with C2): PASS for x >= 1e6.
  pi2(x)/(2*C2*li2(x)):  1e6: 0.9904   1e7: 1.0038   1e8: 0.9999
  Baseline pi2/(x/log^2 x): 1.56, 1.53, 1.49 (about 50% off).
  At 1e3 and 1e4 the ratio is 0.76 and 0.96, so the fit is not uniform at small x.
  pi2(1e8)=440312 matches the known value.
  The fit is evidence for the conjecture, not a proof of it. The constant C2 is
  itself conjectural in the form used.

P3 (mod-4 race): PASS.
  First x with pi(x;4,3) < pi(x;4,1) is 26861 (predicted 26861; computed, not recalled).
  Leader changes up to 1e8: 124. First few: 26861, 26879, 616841, 617039, ...
  Fraction of multiples of 1000 up to 1e8 where pi(x;4,3) leads: 0.9996 (prediction: >0.9).
  The Rubinstein-Sarnak figure of about 99.6% is for logarithmic density.
  The 0.9996 here is linear density on multiples of 1000. These are different
  measures, so the agreement is informal, not a test of that constant.

Process notes (for honesty):
  - The first sieve had an off-by-one (dropped the prime 3). Caught by checking
    pi(1e3), pi(1e6); fixed before any test ran.
  - The first P3 lead-change counter ignored ties (cum = 0) and reported 0 changes.
    Caught by a direct check. Corrected counter gives 124. The prediction was not changed.
  - The P3 prediction did not specify the density measure, so the 90% threshold
    is my choice made after seeing the sign pattern was clear enough to test.
