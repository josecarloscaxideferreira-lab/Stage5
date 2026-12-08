# Stage 4 results: corrected interval statistic on (1e6, 1e7], 20 frozen characters (PREDICTION_STAGE4.md)

Scale (primary, tail excluded, tolerance 0.85 to 1.15): 4 of 20 pass. Median 0.878, mean 1.077, range 0.164 to 4.588.
Scale (tail included): 4 of 20 pass. Median 0.727.
Aggregate: sum of observed / sum of predicted = 1.04 (not a pre-registered test; the 20 are a selected extreme sample).
Convergence (subset 2, 8, 12, 16, 20; |ratio100 - ratio60| < 0.05): FAIL. Changes 2.06, 0.12, 0.10, 0.21, 0.02.
Ordering (10 frozen pairs): 10 of 10 predicted orders match observed orders. PASS.
Residuals against conductor: correlation of log(ratio60) with log(conductor) = -0.09.

Decomposition of Total(60): diagonal and cross terms are of comparable size and often have opposite signs.
Example: id 3 (conductor 7) has diagonal 0.022 and cross -0.020, giving Total 0.002. Its Total changes by a factor of about 3 between H = 60 and H = 100.

Reading:
- Pointwise (single-interval) prediction is not controlled by zeros up to height 100. The truncation error of the explicit
  formula for a single interval is of relative size about (log x)^3 / H; for x near 1e7 and H near 100 this is larger than 1.
- The mean-square theorem used in Stage 2 is an average over a window of x. It is the regime in which the zero sums converge.
  The single-interval statistic in Stage 1 and Stage 4 is not an average, so the Stage 2 result does not apply to it directly.
- The earlier checks file (CHECKS_RESULTS.md) said pointwise explicit-formula checks are not meaningful at height 180. The
  Stage 4 protocol nonetheless used a pointwise prediction. That should have been raised before freezing the protocol.
- The aggregate ratio 1.04 is suggestive but not a pre-registered test.
