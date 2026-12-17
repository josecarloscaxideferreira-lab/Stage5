# Robustness of the conductor trend, modulus 630 (see PREDICTION_CONDUCTOR2.md)

Group sizes (from the factorisation, printed by the run): conductor 3:1, 5:3, 7:5, 9:4, 15:3, 21:5, 35:15,
45:12, 63:20, 105:15, 315:60. Total 143. The reviewer's table (9:2, 45:6, 63:10, 315:78) is inconsistent
with the factorisation and is not used.

Q-I4 (identity on intervals): PASS. Sum over characters of |T|^2/pi_I equals the restricted chi-square to
     4e-15 relative on (1e5, 1e6] and (1e6, 1e7].
Q-I1 (median, x = 1e6): PASS. Spearman 0.864 (p = 0.001).
Q-I2 (leave one out, 10 groups): PASS. Spearman 0.867 (p = 0.001).
Q-I3 (increments on disjoint intervals): PASS. Spearman 0.800 (p = 0.003) on (1e5, 1e6] and 0.682 (p = 0.021)
     on (1e6, 1e7]. The two intervals contain disjoint primes.

Mean per character, cumulative to 1e6 / increment (1e5,1e6] / increment (1e6,1e7] / median cumulative:
  3:  0.015 / 0.002 / 0.041 / 0.015     15: 0.005 / 0.015 / 0.015 / 0.007
  5:  0.045 / 0.042 / 0.033 / 0.032     21: 0.032 / 0.026 / 0.020 / 0.036
  7:  0.029 / 0.016 / 0.021 / 0.004     35: 0.046 / 0.042 / 0.109 / 0.036
  9:  0.025 / 0.037 / 0.026 / 0.025     45: 0.116 / 0.145 / 0.069 / 0.071
                                        63: 0.137 / 0.131 / 0.110 / 0.055
                                        105: 0.250 / 0.263 / 0.216 / 0.138
                                        315: 0.239 / 0.254 / 0.207 / 0.166

Caveats:
- The rank correlation with log d is high, but the ordering is not purely by d. For example, conductor 9
  (mean 0.025) lies below conductor 35 (0.046), and conductor 15 is the smallest of the groups with three or more characters.
  An additive model in the local conductors (d3, d5, d7) is the next test; not yet run.
- The conductor-3 group has one character and is noisy, but it does not drive the rank statistics.
- Median and mean differ substantially within large groups (315: median 0.166, mean 0.239), so the within-group
  distribution is right-skewed.
