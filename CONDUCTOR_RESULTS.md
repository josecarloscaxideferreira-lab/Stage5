# Conductor decomposition for modulus 630 (see PREDICTION_CONDUCTOR.md)

P-G1 (identity): PASS. Sum of group contributions equals the direct chi2 to about 1e-14 at x = 1e5 and 1e6.
P-G2 (per-character contribution grows with conductor): PASS at x = 1e6, Spearman rho = 0.827 (p = 0.002, 11 groups).
   Same sign at x = 1e5 (rho = 0.845, p = 0.001) and x = 1e7 (rho = 0.682, p = 0.021).

Per-character C_d = A_d * log x / n_d at x = 1e6:
  d:   3    5    7    9   15   21   35   45   63  105  315
  C_d: 0.20 0.62 0.40 0.34 0.06 0.45 0.64 1.60 1.90 3.46 3.30
  n_d: 1    3    5    4    3    5    15   12   20   15   60

Caveats:
- Single-character groups (d = 3, n = 1) fluctuate strongly with x (0.58, 0.20, 0.87 at 1e5, 1e6, 1e7).
  Only the broad trend across groups is stable.
- x values are nested, so the trend is a description, not an independent test.
- The conductor effect offers a candidate explanation for the modulus dependence in the previous experiment:
  for larger q, most characters have large conductor, so the average per-character contribution, C(q),
  should rise with q. Testing that needs the same decomposition for 2310, which has not been run.
