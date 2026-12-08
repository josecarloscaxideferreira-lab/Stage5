# Pre-registered before running (Stage 3: corrected statistic for all 143 characters mod 630)

Corrected sum S'(x) = S(x) + (1/2) sum_{p<=sqrt x} chi(p)^2 + (1/3) sum_{p<=x^(1/3)} chi(p)^3 (primes > 7 only).
Window statistic O_win = mean over 600 log-spaced x in [1e5,1e8] of |S'(x)|^2 / pi(x) * log x (the Stage 2 definition).
Interval statistic A'_I = |S'(b) - S'(a)|^2 / pi_I, for I1 = (1e5,1e6], I2 = (1e6,1e7], I3 = (1e7,1e8].
Uncorrected interval statistic A_I (Stage 1 definition) recomputed as a check; it must reproduce the Stage 1 table.

P-S3a: Spearman(O_win, log d) over all 143 characters is positive with p < 0.01.
P-S3b: Spearman(A'_I2, log d) and Spearman(A'_I3, log d) are both positive with p < 0.01.
P-S3c: R^2 of log O_win on log d is below 0.5.
P-S3d: the corrected Spearman on I2 has the same sign as the uncorrected Stage 1 value (0.48) and differs from it by less than 0.15.
Not pre-registered and reported descriptively: within-conductor coefficient of variation; real versus non-real medians.
written 2026-12-07T23:44:40Z
