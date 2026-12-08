# Pre-registered before running (conductor groups for modulus 630)

Characters mod 630 = products of characters mod 9 (index j in 0..5), mod 5 (k in 0..3), mod 7 (l in 0..5).
Conductor = d3 * d5 * d7 with d3 = 1 (j=0), 3 (j=3), 9 (j in {1,2,4,5}); d5 = 1 (k=0) or 5; d7 = 1 (l=0) or 7.
Eleven nonprincipal conductor groups with character counts n_d: 3(1), 5(3), 7(5), 9(4), 15(3), 21(5),
35(15), 45(12), 63(20), 105(15), 315(60). Total 143.

Per-group contribution A_d(x) = (1/pi_q(x)) * sum over chi in group d of |S_x(chi)|^2, with S_x(chi) = sum over
primes p <= x, p not dividing 630, of chi(p). The groups sum to chi2(x; 630) exactly (identity check).
Normalised per-character value: C_d(x) = A_d(x) * log(x) / n_d.

P-G1 (identity): sum over groups of A_d(x) equals chi2(x;630) computed from class counts, to 1e-9 relative.
P-G2 (conductor dependence): at x = 1e6, the Spearman rank correlation between C_d and log(d) across the 11
     groups is positive. Basis: the zero density of L(s,chi) grows like log(d), so per-character
     contributions should grow with conductor. This is a sign prediction, not a magnitude prediction.
Note: nested x values are not independent samples; no significance is claimed from repeated x.
written 2026-12-06T21:32:39Z
