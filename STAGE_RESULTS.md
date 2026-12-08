# Stage 1 (individual characters, modulus 630) and Stage 2 pilot (zero sums, modulus 30)

## Stage 1: CHARACTER_TABLE_630.csv (143 characters, all three intervals)
I-A (Spearman of A(I2) with log d, 143 characters): rho = 0.480, p = 1.4e-9. PASS.
I-B (R^2 of log A(I2) on log d): 0.253 < 0.5. PASS. Conductor explains about a quarter of the variance.
I-C (reality, reported): 7 real nonprincipal characters, median A(I2) = 0.041; 136 non-real, median 0.092.
     Only seven real characters, so this comparison is weak.
I-D (replication on I3): Spearman rho = 0.521, p = 2.5e-11. PASS.
Within-conductor spread is large: coefficient of variation 0.3 to 1.2 across conductor groups.
Individual characters differ by large factors within a conductor group (conductor 315: 0.010 to 0.84).

## Stage 2 pilot: zero sums for the seven characters mod 30 (zeros to 180 plus density tail)
Prediction: A'(x) log x / pi-normalisation tends to Sigma = sum over all zeros of 1/|rho|^2, after removing the
prime-square and prime-cube corrections from the prime sums.

Pre-registered statistic (median ratio): FAIL. Medians 0.41 to 0.86.
Diagnosis: for random-phase sums |S|^2 is roughly exponential, with median ln 2 = 0.69 of its mean.
Revised statistic (mean ratio over 1000 log-spaced x in [1e5, 1e7]), reported as a revision, not a pass:
  chi3 (cond 3):            Sigma 0.113, mean ratio 1.07
  chi5_sq (cond 5, real):   Sigma 0.157, mean ratio 1.08
  chi3_chi5_sq (cond 15):   Sigma 0.459, mean ratio 1.00
  chi5 and chi5_conj (5):   Sigma 0.203, mean ratio 0.95 each
  chi3_chi5 and conj (15):  Sigma 0.408, mean ratio 1.08 each
All seven fall in [0.95, 1.08]. Sigma varies by a factor of four across these characters, and the ratio stays near 1.

Caveats:
- Seven characters, all of conductor 3, 5 or 15, so the test is narrow.
- The 1000 grid points are correlated in log x over a range of 4.6 units, so the effective sample is much smaller.
- The zero density only approaches its asymptotic form at larger conductors. For conductors up to 15 the
  expected linear dependence of Sigma on log d is not yet testable.
- Extending the mechanism test to the 143 characters mod 630 requires zeros of 143 L-functions to large height.
