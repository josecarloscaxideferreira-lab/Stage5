# Floor diagnostics: results (see PREDICTION_FLOOR.md for pre-registrations)

## Tested and ruled out
- P-F1, float64 summation: fsum vs pairwise differ by at most 2.3e-10 absolute at x = 1e8, sigma = 0.05.
  Round-off is not the floor (floor is about 2e-6 absolute at h = 180). PASS.
- P-F5, low-zero ordinates: refined zeros < 40 agree with 30-digit recomputation to float64 resolution.
  PASS. Ordinate error is not the source of the remaining sigma = 0.1 residual growth.
- Truncation at sigma = 0.1 (refined zeros): rms 3e-4 to 1e-3 at height 80, 3e-5 to 6e-5 at 90,
  7e-7 to 1.8e-6 at 100, 2.5e-7 at 110 and at 120 (flat). Height 100 was truncation-affected; the
  floor from 110 on is not truncation. P-F3 (drop >= 10x to 1e-7 at height 110): FAIL.

## Odd trivial-zero term (post hoc, but standard)
Spectral side omitted T = -x^{-1} w-hat(-1) for each odd character (chi3, chi3_chi5_sq, chi5,
chi5_conjugate), entering as E += (1/8) Re(conj(chi(a)) - 1) T. w-hat(-1) = 0.179973 at sigma = 0.1.
Added after the floor was measured; the term is in the standard explicit formula for odd characters.
sigma = 0.1, height 110, refined zeros:
  without term: rms 2.5e-7 (spokes 7-23), 4.9e-7 (spoke 29)
  with term:    rms 5.6e-8 (7), 3.2e-8 (11), 3.7e-8 (13), 3.7e-8 (17), 4.2e-8 (19), 4.6e-8 (23), 1.7e-8 (29)
  relRMS with term: 2e-11 to 6e-11.
P-F4 (rms <= 5e-8 on every spoke): NEAR MISS on spoke 7 (5.6e-8).
sigma = 0.05, height 180: the term changes rms from 1.5-2.2e-6 to 1.5-2.2e-6 (negligible). That floor
is truncation.

## Remaining
- After the odd term, the sigma = 0.1 residual grows with x (spoke 7: 2e-9 at low x, 1.2e-7 at high x),
  about 1e-10 relative at x = 1e8. Not explained. Not zeros, not summation, not truncation at 110+.
  Candidates not yet tested: Mellin quadrature in float64 at sigma = 0.1 (converged to 1e-15 only at
  sigma = 0.05), and the spectral-side float evaluation.
- PARI cross-check still not run.

## Corrections to earlier statements in this exchange
- The C6 miss was not a tail-estimate error. The refined height-180 residual (1.5e-6 to 2.2e-6 rms)
  matches the original tail estimate (about 2e-6 at x = 1e8). The stored-zero floor (about 4e-5) hid the drop.
- The ratio |w-hat(gamma)| at sigma = 0.05 versus 0.1 is about 54 at gamma = 50 and about 400 at gamma = 60,
  not 27. My earlier 27 was wrong.
- The float64 round-off explanation for the floor is ruled out (P-F1). Do not state it in the paper.

## Paper numbers (replace earlier ones)
- sigma = 0.1, zeros to 110 refined, odd trivial-zero term included: relRMS 2e-11 to 6e-11 (500 points, [1e5, 1e8]).
- sigma = 0.1, zeros to 110 refined, odd term omitted: relRMS 2e-10 to 5e-10.
- sigma = 0.1, zeros to 100 refined: relRMS 6e-10 to 2e-9, truncation-affected; do not quote.
- sigma = 0.05, zeros to 180 refined low zeros: relRMS about 2e-9, truncation-limited.
- sigma = 0.05, zeros to 150: relRMS 3e-7 to 7e-7, truncation-limited.
