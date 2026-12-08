# 20-character study: results under the frozen protocol (PROTOCOL_20.md)

Observed = mean over 600 log-spaced x in [1e5,1e8] of |S'(x)|^2/pi(x) * log x, with S' the prime-square/cube-corrected sum (primary, fixed before computing).
Predictions: M_H = finite-window mean-square prediction from zeros with |gamma| <= H; tail = density-based diagonal tail beyond H (reported separately).

| id | conductor | Stage 1 A(I2) | Observed S' | M60 | ratio60 | ratio60 + tail | M100 | ratio100 | |change| 60->100 | diag-only ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 0.0050 | 0.1879 | 0.1746 | 1.076 | 0.938 | 0.1831 | 1.026 | 0.050 | 1.059 |
| 2 | 5 | 0.0895 | 0.1592 | 0.1389 | 1.147 | 0.967 | 0.1487 | 1.071 | 0.076 | 1.219 |
| 3 | 7 | 0.0096 | 0.2169 | 0.2010 | 1.079 | 0.949 | 0.2106 | 1.030 | 0.049 | 0.952 |
| 4 | 7 | 0.0284 | 0.2073 | 0.1909 | 1.086 | 0.949 | 0.2005 | 1.034 | 0.052 | 1.091 |
| 5 | 9 | 0.0083 | 0.2639 | 0.2576 | 1.025 | 0.921 | 0.2669 | 0.989 | 0.036 | 1.051 |
| 6 | 9 | 0.0437 | 0.3049 | 0.3004 | 1.015 | 0.926 | 0.3104 | 0.982 | 0.033 | 0.962 |
| 7 | 15 | 0.0011 | 0.4133 | 0.4207 | 0.982 | 0.914 | 0.4327 | 0.955 | 0.027 | 0.966 |
| 8 | 15 | 0.0219 | 0.3996 | 0.3942 | 1.014 | 0.938 | 0.4042 | 0.988 | 0.025 | 1.063 |
| 9 | 21 | 0.0045 | 0.4443 | 0.4426 | 1.004 | 0.934 | 0.4550 | 0.977 | 0.027 | 1.010 |
| 10 | 21 | 0.0372 | 0.7317 | 0.7424 | 0.985 | 0.943 | 0.7546 | 0.970 | 0.016 | 1.030 |
| 11 | 35 | 0.0029 | 0.6548 | 0.6733 | 0.972 | 0.923 | 0.6871 | 0.953 | 0.020 | 1.023 |
| 12 | 35 | 0.4215 | 1.0403 | 1.0580 | 0.983 | 0.951 | 1.0695 | 0.973 | 0.011 | 0.969 |
| 13 | 45 | 0.0070 | 0.9021 | 0.9253 | 0.975 | 0.937 | 0.9382 | 0.962 | 0.013 | 0.934 |
| 14 | 45 | 0.1428 | 0.9776 | 0.9917 | 0.986 | 0.950 | 1.0060 | 0.972 | 0.014 | 1.008 |
| 15 | 63 | 0.0084 | 1.0323 | 1.0658 | 0.969 | 0.934 | 1.0791 | 0.957 | 0.012 | 1.002 |
| 16 | 63 | 0.3135 | 1.8306 | 1.8147 | 1.009 | 0.987 | 1.8301 | 1.000 | 0.009 | 0.892 |
| 17 | 105 | 0.0272 | 1.0436 | 1.0636 | 0.981 | 0.944 | 1.0781 | 0.968 | 0.013 | 1.001 |
| 18 | 105 | 0.5289 | 5.6681 | 4.6318 | 1.224 | 1.213 | 4.6469 | 1.220 | 0.004 | 1.208 |
| 19 | 315 | 0.0100 | 1.3941 | 1.4253 | 0.978 | 0.946 | 1.4432 | 0.966 | 0.012 | 0.902 |
| 20 | 315 | 0.8397 | 5.7517 | 4.7017 | 1.223 | 1.211 | 4.7200 | 1.219 | 0.005 | 1.082 |

## Frozen criteria
A (scale, tail excluded, H=60): 18 of 20 within [0.85, 1.15]. Median 1.006, mean 1.036, min 0.969, max 1.224. Failures: ids 18 and 20 (max-contribution characters of conductors 105 and 315, both 1.22).
A' (scale, tail included): 18 of 20 within tolerance. Median 0.944, mean 0.969, min 0.914, max 1.213.
B (within-conductor ordering): predicted order matches observed S' order in 10 of 10 pairs (PASS).
   Note: the Stage 1 high/low labels match the observed S' order in 7 of 10 pairs; they disagree for conductors 5, 7 and 15.
C (height stability, subset 2, 8, 12, 16, 20): max |ratio100 - ratio60| = 0.076 (id 2), others 0.005 to 0.025. FAIL as defined.
   With the tail included, the change is 0.000 to 0.007 for every subset member: the H=60 to H=100 difference is the diagonal tail beyond 60.

## Diagnostics
Uncorrected S (no prime-square/cube terms) ratios are far from 1 for several characters: id 2 (10.4), id 3 (7.2), id 7 (3.8), id 12 (2.3). The corrected S' is the explicit-formula object, and the choice was fixed before computing.
Cross terms: for id 16, the diagonal prediction (2.05) exceeds the full prediction (1.81), so the finite-window correction is material for some characters.
