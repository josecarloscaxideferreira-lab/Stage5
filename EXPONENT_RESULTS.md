# Conductor exponent beta, moduli 630 and 2310 (see PREDICTION_EXPONENT.md)

Model: log(mean per-character contribution) = alpha + beta log(d), OLS over conductor groups.
Contribution on interval I: |sum over p in I of chi(p)|^2 / pi_I.

Modulus 630 (11 groups):
  I1 = (1e5, 1e6]:  beta = 0.878 +/- 0.175  (95% CI 0.48 to 1.27)
  I2 = (1e6, 1e7]:  beta = 0.533 +/- 0.140  (95% CI 0.22 to 0.85)
  E1 (|difference| < 0.2): difference = 0.345. FAIL as pre-registered.
     The difference is about 1.5 combined standard errors, so the data do not show the exponent changing.
     They also do not show it constant at the 0.2 precision I specified; the threshold was tighter than the
     uncertainty warrants.

Modulus 2310 (15 groups; 479 characters, one per nonprincipal character):
  I2 = (1e6, 1e7]:  beta = 0.488 +/- 0.099  (95% CI 0.27 to 0.70)
  I1 = (1e5, 1e6]:  beta = 0.745 +/- 0.132
  E2 (positive, CI above 0 on I2): PASS.
  E3 (|beta_2310 - beta_630| < 0.2 on I2): difference = 0.046. PASS.
     On I1 the difference is 0.13, also below 0.2.

E4 (functional form, 630, I2, original scale):
  RSS power model = 0.01417, RSS semi-log model = 0.01521. The power model fits slightly better,
  but the difference is about 7% with 9 residual df, which does not discriminate.

Reading:
- The exponent is positive at both moduli and both intervals, and the two moduli agree on I2 (and nearly on I1).
- The value is not stable within modulus 630 at the precision claimed: beta lies between about 0.5 and 0.9,
  and the earlier 0.64 was a nested-cumulative estimate, not an interval-stable one.
- The power form is not distinguished from a semi-log form on these data.
- Groups are structured categories built from shared primes, and the standard errors are approximate.
