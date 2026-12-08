# Additive local-conductor model, modulus 630 (see PREDICTION_ADDITIVE.md)

Data: 11 nonprincipal (d3, d5, d7) cells. Response R1 = log median per-character contribution at x = 1e6.
Robustness response R2 = log mean per-character contribution on (1e6, 1e7].

Global model G: log(R) = a + b log d. Fitted (R1): b = 0.637, RSS = 5.18.
Additive model A: f3, f5, f7 categorical. RSS = 4.69 (R1), 3.28 (R2).
Interaction model I: A plus d3*d7 interaction. RSS = 2.34 (R1), 3.20 (R2).

P-M1 (A vs G, 3 extra parameters, 6 residual df):
  R1: F(3,6) = 0.20, p = 0.89. FAIL.
  R2: F(3,6) = 0.12, p = 0.94. FAIL.
  The global conductor model fits as well as the additive local model.
P-M2 (I vs A, 2 extra parameters, 4 residual df), interaction d3=3 x d7=7 and d3=9 x d7=7:
  R1: F(2,4) = 2.01, p = 0.25. PASS (additive adequate).
  R2: F(2,4) = 0.05, p = 0.95. PASS.

Additive effects, R1 (log scale): d3=3 +0.81, d3=9 +1.68, d5=5 +1.15, d7=7 +0.95 (relative to conductor 1).
Scaled by log of each local conductor: mod 9: 0.77, mod 5: 0.71, mod 7: 0.49.
The mod-7 effect is smaller, but with 11 cells this is not tested.

Caveats:
- Power is low: 6 residual df. A non-significant F-test does not show that the local effects are equal.
- Only one interaction (d3 x d7) was tested. d3 x d5 and d5 x d7 cannot be tested with 4 residual df.
- The 11 cells are built from shared primes, so these are descriptive comparisons, not independent-sample inference.

Reading: at this resolution the global conductor explains the group-level pattern as well as a model that
treats the three local components separately. There is no detectable special mod-9 effect beyond its
contribution to the conductor. The pattern is roughly proportional to log(local conductor), with a common
slope near 0.6–0.8 for mod 9 and mod 5.
