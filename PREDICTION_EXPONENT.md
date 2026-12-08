# Pre-registered before running (conductor exponent beta, moduli 630 and 2310)

Model: log(mean per-character contribution in conductor group d) = alpha + beta * log(d), fitted by OLS over the
nonprincipal conductor groups. Contributions use disjoint prime intervals I1 = (1e5, 1e6] and I2 = (1e6, 1e7].
Per-character contribution on an interval: |sum over p in I of chi(p)|^2 / pi_I, averaged over characters in each group.

E1 (stability across disjoint intervals, modulus 630): |beta_I1 - beta_I2| < 0.2, and both slopes positive.
E2 (positive exponent, modulus 2310, interval I2): beta > 0 with its 95% confidence interval excluding 0.
E3 (exponent transfers across moduli, interval I2): |beta_2310 - beta_630| < 0.2.
E4 (functional form, descriptive): on the original contribution scale, compare the residual sum of squares of the
    power model (log Y on log d) with the semi-log model (Y on log d). No direction is predicted.

Caveats: the conductor groups are structured categories built from shared primes. Standard errors from OLS on
11 (630) and 15 (2310) groups are approximate. The mod-2310 group sizes are unequal, with conductor 11 groups
large and some groups of one or two characters.
written 2026-12-06T21:39:02Z
