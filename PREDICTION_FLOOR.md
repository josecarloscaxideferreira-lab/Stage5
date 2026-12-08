# Pre-registered before running (floor diagnostics)

P-F1 (summation round-off): at x in {1e5, 1e6, 1e7, 1e8}, sigma = 0.05, the arithmetic side
      summed with math.fsum (correctly rounded sum of float64 terms) and with np.sum (pairwise)
      differ by less than 1e-9 absolute. If so, float summation is not the floor, which is
      about 2e-6 absolute at h = 180.
P-F2 (truncation at sigma = 0.1): with refined zeros, rms residual at TMAX = 90 is at least
      2x the rms residual at TMAX = 100. If the ratio is near 1, truncation is not the cause
      of the sigma = 0.1 floor (about 1e-6 absolute).
Basis: round-off spread measured earlier was about 1.4e-8 absolute at x = 1e8 (bincount vs
np.sum), well below the floor. Tail estimate at TMAX = 90 is about 2e-6 absolute at x = 1e8.
written 2026-12-06T12:13:11Z

P-F3 (sigma = 0.1 floor is truncation?): zeros <= 106 refined, zeros above 106 stored (verified
      to 3e-14). If the height-100 floor (rms 7e-7 to 1.8e-6) is truncation, extending to height
      110 drops the rms by at least 10x, to 1e-7 or below on every spoke.
Observed so far (refined zeros): TMAX 80 -> 3e-4 to 1e-3 rms; TMAX 90 -> 2.6e-5 to 6e-5; TMAX 100 ->
7e-7 to 1.8e-6. Ratios about 30x per 10 units, so the tail is still shrinking at 100.
written 2026-12-06T12:15:05Z

Result of P-F3: FAIL as written. TMAX 110 -> rms 2.5e-7 (spokes 7-23), 4.9e-7 (spoke 29);
TMAX 120 -> the same. The height-100 floor was partly truncation, but a flat floor of about
2.5e-7 remains, not explained by truncation.

P-F4 (odd trivial zero): the spectral side omits the s = -1 trivial-zero term of the odd
      characters, T = -x^{-1} w-hat(-1), entering as E += (1/8) Re(conj(chi(a)) - 1) T for each
      odd character (chi3, chi3_chi5_sq, chi5, chi5_conjugate). Estimate: rms about 2.6e-7 from
      the grid average of (1e-6 * 1e5/x)^2, which matches the flat floor.
      Prediction: with this term added, sigma = 0.1, height 110 gives rms at most 5e-8 on every
      spoke (a drop of at least 5x from 2.5e-7).
written 2026-12-06T12:17:10Z

Result of P-F4: near miss. With the odd term, sigma = 0.1, height 110: rms 5.6e-8 (spoke 7), 3.2e-8 to 4.6e-8
(spokes 11-23), 1.7e-8 (spoke 29). Threshold 5e-8 missed on spoke 7 by about 12%. Drop factor 4.5 to 13.
The residual is no longer 1/x: it grows with x (spoke 7: 2e-9 at low x, 1.2e-7 at high x), so a
residual term that scales with the signal remains.
P-F5 (low-zero ordinate error): refined zeros with gamma < 40 agree with an independent 30-digit
      recomputation to better than 1e-10. If the residual growth comes from them, this fails.
written 2026-12-06T12:19:04Z
