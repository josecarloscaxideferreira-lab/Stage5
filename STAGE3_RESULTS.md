# Stage 3: corrected statistic for all 143 characters mod 630 (see PREDICTION_STAGE3.md)

Sanity: uncorrected interval values reproduce the Stage 1 table (max difference 1.8e-13).

| Statistic | Spearman with log d | p | R^2 of log on log d | Within-conductor CV (median, range) | Real median (n=7) | Non-real median (n=136) |
|---|---|---|---|---|---|---|
| Uncorrected I2 (Stage 1) | +0.480 | 1.4e-9 | 0.253 | 0.77 (0.32 to 1.20) | 0.041 | 0.092 |
| Corrected I1 (1e5,1e6] | +0.564 | 2.2e-13 | 0.261 | not computed | not computed | not computed |
| Corrected I2 (1e6,1e7] | +0.515 | 4.7e-11 | 0.321 | 0.77 (0.01 to 0.99) | 0.014 | 0.094 |
| Corrected I3 (1e7,1e8] | +0.512 | 6.3e-11 | 0.222 | not computed | not computed | not computed |
| Corrected window (Stage 2 statistic) | +0.783 | 6.5e-31 | 0.716 | 0.34 (0.02 to 1.00) | 0.413 | 1.877 |

Pre-registered outcomes:
P-S3a (window positive, p < 0.01): PASS.
P-S3b (corrected I2 and I3 positive, p < 0.01): PASS.
P-S3c (R^2 of window statistic below 0.5): FAIL, R^2 = 0.72.
P-S3d (corrected I2 same sign as uncorrected and within 0.15): PASS (0.515 vs 0.480).

Ordering agreement across the 10 frozen conductor pairs:
- Corrected I2 ordering agrees with the corrected window ordering in 7 of 10 pairs.
- Zero-based prediction agrees with the window ordering in 10 of 10 pairs (STAGE / RESULTS_20.md).
So the within-conductor discrimination depends on which corrected statistic is used.

Reading:
- The conductor association survives the correction at the interval level (rho about 0.51 to 0.56).
- The window statistic is much more conductor-determined (R^2 0.72, CV 0.34). This is consistent with the zero prediction
  depending on conductor, but it means the Stage 1 variance figure (R^2 about 0.25) is specific to single-interval statistics.
- The zero prediction has been tested only on the window statistic. It has not yet been tested on the corrected interval
  statistic that Stage 1 used.
