# Exponent and functional form, moduli 630 and 2310, three disjoint intervals

Group-mean contributions per conductor; OLS fits of three forms (see PREDICTION_EXPONENT2.md, PREDICTION_FORM.md).

Exponent beta (power law, log Y on log d):
  630:  I1 0.878 +/- 0.175,  I2 0.533 +/- 0.140,  I3 0.729 +/- 0.168
  2310: I1 0.745 +/- 0.132,  I2 0.488 +/- 0.099,  I3 0.638 +/- 0.120

Pre-registered tests on (1e7,1e8]:
  F1 (630, |beta_I3 - beta_I2| < 0.2): difference 0.196. PASS, marginal.
  F2 (2310, |beta_I3 - beta_I2| < 0.2): difference 0.150. PASS.
  F3 (cross-modulus on I3, < 0.2): difference 0.091. PASS.

Functional form (RSS on the original scale within each fit):
  630  I1: power 0.0485, semi-log 0.0325, log-power 0.0189, gamma 2.53
  630  I2: power 0.0142, semi-log 0.0192, log-power 0.0246, gamma 1.30
  630  I3: power 0.0127, semi-log 0.0072, log-power 0.0043, gamma 2.10
  2310 I1: power 0.4033, semi-log 0.1402, log-power 0.0835, gamma 2.57
  2310 I2: power 0.0474, semi-log 0.0645, log-power 0.0374, gamma 1.51
  2310 I3: power 0.0820, semi-log 0.0509, log-power 0.0181, gamma 2.14

G1 (log-power beats semi-log in all six): FAIL. It loses on 630 I2.
G2 (gamma in [1.5, 2.5] in all six): FAIL. 630 I2 gives 1.30.

Reading:
- The sign is stable: beta > 0 in all six fits, and the three 630 estimates (0.88, 0.53, 0.73) are
  compatible within their errors. The 630 I1 vs I2 gap is about 1.6 combined standard errors.
- The shape is not stable. On I1 and I3 the log-power form fits best, with gamma about 2.1–2.6.
  On I2 the power law fits best (630) or the log-power form fits best (2310), with gamma about 1.3–1.5.
- The zero-density heuristic, corrected: the sum over zeros of 1/|rho|^2 is linear in log d, so Y should be
  linear in log d. The I3 fits disagree with that, but the I2 fits are close to it. The heuristic does not
  settle the form.
- Groups with one or three characters (conductors 3 and 5) carry high leverage in the log-scale fits. This is
  the first check to run: refit excluding groups with fewer than three characters.
