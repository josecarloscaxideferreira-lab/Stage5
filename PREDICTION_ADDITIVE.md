# Pre-registered before running (additive local-conductor model, modulus 630)

Groups: the 11 nonprincipal (d3, d5, d7) cells. Principal (1,1,1) excluded.
Responses (log scale):
  R1 = log of the median per-character contribution at x = 1e6 (cumulative), primary.
  R2 = log of the mean per-character contribution on (1e6, 1e7], independent-interval robustness check.
Models:
  G (global): R = a + b log d, 2 parameters (9 residual df).
  A (additive): R = a + f3(d3) + f5(d5) + f7(d7), 5 parameters (6 residual df). G is a special case of A.
  I (additive + d3*d7 interaction): A plus 2 interaction terms, 7 parameters (4 residual df).
Comparisons (F-tests):
  P-M1: A improves on G (extra 3 parameters). Prediction: p < 0.05 for R1.
  P-M2: I improves on A (extra 2 parameters). Prediction: p > 0.05 for R1, i.e. the additive model is adequate.
Caveat recorded in advance: the 11 cells are structured categories built from shared primes; F-test p-values
are descriptive, not independent-sample inference.
written 2026-12-06T21:36:30Z
