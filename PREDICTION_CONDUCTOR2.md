# Pre-registered before running (robustness of the conductor trend, modulus 630)

Group sizes are fixed by the factorisation: conductor 9 has 4 characters, 45 has 12, 63 has 20, 315 has 60
(d3 = 9 has 4 primitive characters mod 9; d5 = 5 has 3; d7 = 7 has 5). The reviewer's table (2, 6, 10, 78)
is inconsistent with this and is recorded as an error.

Q-I1 (median): at x = 1e6, Spearman(median per-character contribution, log d) over the 11 groups is positive.
Q-I2 (leave-one-out): removing the largest-contribution character from each group with n >= 2 (10 groups),
     Spearman(mean per-character contribution of the rest, log d) is positive.
Q-I3 (increments, independent samples): for the disjoint intervals (1e5, 1e6] and (1e6, 1e7], the Spearman
     of per-character mean |T_chi|^2 / pi_I against log d is positive in BOTH intervals.
     Here T_chi = sum over primes p in I, p not dividing 630, of chi(p), and pi_I counts those primes.
Q-I4 (identity on intervals): for each interval, the sum over characters of |T_chi|^2 / pi_I equals the
     chi-square of class counts restricted to that interval, to 1e-9 relative.
written 2026-12-06T21:34:41Z
