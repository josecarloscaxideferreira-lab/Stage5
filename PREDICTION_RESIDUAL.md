# Pre-registered before running (residual at sigma = 0.1, height 110, odd term)

P-T1 (truncation): rms residual at TMAX = 120 and 130 (zeros_mixed180.json, odd term) is within
     20% of TMAX = 110 on every spoke. A truncation-limited residual would drop by at least 2x.
P-T2 (scaling): log-log slope of rms residual against x (grid bins) is about 0.5 if the residual
     is a truncation-type term (tail scales as sqrt(x)), and clearly above 0.8 if it scales
     like x. Observed rough values: 2e-9 at x~1e5.4, 1.2e-7 at x~1e7.7, a slope near 0.7.
P-C1 (code check): the arithmetic side in corr_odd.py includes prime squares p^2 for all primes p
     <= sqrt(1.8e8) = 13416, including p = 9001. Including p in (4500, 13416] changes the arithmetic
     side at x = 1e8 by O(1e3) per spoke (document estimate); if the code omitted them the residual
     would be O(1e3), not 1e-7.
written 2026-12-06T12:33:00Z
