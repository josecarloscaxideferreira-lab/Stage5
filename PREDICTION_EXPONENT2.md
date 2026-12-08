# Pre-registered before running (exponent on (1e7, 1e8], moduli 630 and 2310)

Same definitions as PREDICTION_EXPONENT.md: per-character contribution |T_chi(I)|^2 / pi_I on interval I,
group means per conductor, OLS of log(mean) on log(d). Intervals I2 = (1e6,1e7] (repeat) and I3 = (1e7,1e8].

F1 (modulus 630 stability, I2 vs I3): |beta_I3 - beta_I2| < 0.2 and beta_I3 > 0.
F2 (modulus 2310 stability, I2 vs I3): |beta_I3 - beta_I2| < 0.2 and beta_I3 > 0.
F3 (cross-modulus on I3): |beta_2310,I3 - beta_630,I3| < 0.2.
F4 (functional form on I3, descriptive, no direction predicted): residual sum of squares on the original scale for
    the power model (log Y on log d), the semi-log model (Y on log d), and the log-power model
    (log Y on log log d, i.e. Y proportional to (log d)^gamma).
Recorded before running: the random-matrix heuristic sketched in conversation suggests the per-character
contribution may grow with log d rather than as a power of d. That argument is crude, so F4 is descriptive only.
written 2026-12-06T21:41:28Z
