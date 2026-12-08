# Stage 4c results (frozen protocol v4, checksum fa9b36cde7159a1f965d08b7fa358247a014b68b3af8a03a7163538aa6bc3608)

Checks before computation: C1 PASS (stored zeros through height 100 reproduced exactly, 40/40 L-functions).
C2 v3 (frozen before amendment): FAIL, 79 of 80 checks (one at id 18, chi, T = 150, S = -2.10). Recorded, not rewritten.
C2 v4 (amended formula, post hoc correction of the +1 term): PASS, 80 of 80 checks; mean S = -0.030, range -1.101 to 1.672.
C2 v4 is algebraically S(v3) + 1 for every check, so it adds no independent evidence about zero completeness.

## S0 (zeros and density model only; no prime sums), tolerance 0.90 to 1.10, all 20 required
| id | d | block zeros (both signs) | W_block | W_density | S0 | result |
|---|---|---|---|---|---|---|
| 1 | 5 | 74 | 0.00507 | 0.00496 | 1.022 | PASS |
| 2 | 5 | 72 | 0.00496 | 0.00496 | 1.001 | PASS |
| 3 | 7 | 80 | 0.00559 | 0.00532 | 1.051 | PASS |
| 4 | 7 | 79 | 0.00528 | 0.00532 | 0.992 | PASS |
| 5 | 9 | 83 | 0.00556 | 0.00560 | 0.993 | PASS |
| 6 | 9 | 82 | 0.00566 | 0.00560 | 1.012 | PASS |
| 7 | 15 | 92 | 0.00618 | 0.00615 | 1.005 | PASS |
| 8 | 15 | 91 | 0.00616 | 0.00615 | 1.001 | PASS |
| 9 | 21 | 96 | 0.00653 | 0.00652 | 1.002 | PASS |
| 10 | 21 | 95 | 0.00639 | 0.00652 | 0.981 | PASS |
| 11 | 35 | 105 | 0.00715 | 0.00707 | 1.012 | PASS |
| 12 | 35 | 102 | 0.00704 | 0.00707 | 0.996 | PASS |
| 13 | 45 | 107 | 0.00729 | 0.00734 | 0.993 | PASS |
| 14 | 45 | 108 | 0.00729 | 0.00734 | 0.992 | PASS |
| 15 | 63 | 113 | 0.00768 | 0.00771 | 0.997 | PASS |
| 16 | 63 | 113 | 0.00777 | 0.00771 | 1.009 | PASS |
| 17 | 105 | 121 | 0.00834 | 0.00826 | 1.009 | PASS |
| 18 | 105 | 122 | 0.00845 | 0.00826 | 1.023 | PASS |
| 19 | 315 | 140 | 0.00968 | 0.00946 | 1.024 | PASS |
| 20 | 315 | 141 | 0.00957 | 0.00946 | 1.012 | PASS |

S0 result: PASS (20 of 20). Pooled ratio (descriptive): 1.0065.

## Observed comparison (frozen definitions)
| id | d | O-bar | M150 (diagonal D, cross C) | T150 | R150 (tail-included, primary) | R100 | R150-excl (tail excluded) |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 0.2443 | 0.2327 (D 0.2353, C -0.0026) | 0.0127 | 0.9961 | 0.9965 | 1.0502 |
| 2 | 5 | 0.2190 | 0.2078 (D 0.1875, C +0.0203) | 0.0127 | 0.9933 | 0.9932 | 1.0538 |
| 3 | 7 | 0.3035 | 0.2863 (D 0.3159, C -0.0295) | 0.0134 | 1.0127 | 1.0114 | 1.0600 |
| 4 | 7 | 0.2458 | 0.2319 (D 0.2238, C +0.0081) | 0.0134 | 1.0020 | 1.0022 | 1.0599 |
| 5 | 9 | 0.2765 | 0.2604 (D 0.2585, C +0.0019) | 0.0139 | 1.0078 | 1.0065 | 1.0618 |
| 6 | 9 | 0.2919 | 0.2775 (D 0.3001, C -0.0226) | 0.0139 | 1.0015 | 1.0029 | 1.0518 |
| 7 | 15 | 0.3310 | 0.3146 (D 0.3323, C -0.0177) | 0.0151 | 1.0042 | 1.0059 | 1.0522 |
| 8 | 15 | 0.3548 | 0.3403 (D 0.3214, C +0.0189) | 0.0151 | 0.9985 | 0.9985 | 1.0426 |
| 9 | 21 | 0.4277 | 0.4124 (D 0.4362, C -0.0238) | 0.0158 | 0.9989 | 0.9983 | 1.0371 |
| 10 | 21 | 1.0270 | 1.0155 (D 0.9735, C +0.0421) | 0.0158 | 0.9958 | 0.9963 | 1.0112 |
| 11 | 35 | 0.7498 | 0.7309 (D 0.7121, C +0.0189) | 0.0169 | 1.0026 | 1.0018 | 1.0258 |
| 12 | 35 | 1.4352 | 1.4322 (D 1.5708, C -0.1386) | 0.0169 | 0.9904 | 0.9899 | 1.0021 |
| 13 | 45 | 1.1098 | 1.0921 (D 1.3230, C -0.2309) | 0.0175 | 1.0002 | 1.0006 | 1.0162 |
| 14 | 45 | 1.1697 | 1.1522 (D 1.2126, C -0.0605) | 0.0175 | 1.0001 | 1.0006 | 1.0152 |
| 15 | 63 | 1.5166 | 1.4958 (D 1.4233, C +0.0725) | 0.0182 | 1.0017 | 1.0015 | 1.0139 |
| 16 | 63 | 2.3285 | 2.3039 (D 2.4879, C -0.1840) | 0.0182 | 1.0027 | 1.0023 | 1.0107 |
| 17 | 105 | 1.2374 | 1.2221 (D 1.2513, C -0.0291) | 0.0193 | 0.9967 | 0.9962 | 1.0124 |
| 18 | 105 | 2.8791 | 2.8614 (D 3.0836, C -0.2221) | 0.0193 | 0.9994 | 0.9992 | 1.0062 |
| 19 | 315 | 1.7975 | 1.7793 (D 2.0169, C -0.2376) | 0.0217 | 0.9980 | 0.9973 | 1.0102 |
| 20 | 315 | 4.0834 | 4.0874 (D 3.9306, C +0.1567) | 0.0217 | 0.9938 | 0.9934 | 0.9990 |

S1 (all 20 in [0.95, 1.05]): PASS; range 0.9904 to 1.0127; median 0.9998. Secondary count within 0.97 to 1.03: 20 of 20.
S2 (|R150 - R100| < 0.02, subset 2, 8, 12, 16, 20): PASS; largest change 0.0005.
S3 (ordering, 10 frozen pairs, at least 8): PASS, 10 of 10.
S4 (diagnostic): Spearman(T150/M150, log d) = -0.900 (p = 6.8e-8); expected negative: consistent.
Tail-excluded residual trend (descriptive): corr(log R150-excl, log d) = -0.872, range 0.999 to 1.062.

## Interpretation and limits
- S0 is the real test of the density tail: it compares measured and density-model diagonal weights on zeros in (100, 150] alone.
- The tail beyond 150 is only about 1 to 5 per cent of the prediction, so S1 and S2 are weakly sensitive to the tail. S1 success does not by itself validate the tail; S0 does.
- Tail-excluded ratios exceed tail-included ratios by exactly the tail fraction (identity R150-excl = R150 (1 + T150/M150)); the conductor trend in the tail-excluded ratios is accounted for by the tail fraction, which S4 predicts in sign.
- One quadrature warning from the oscillatory tail integral at the 2000 cut-off. Its estimated effect is of order 1e-7 relative to the tail; not separately verified.
- Claims are limited to the 20 selected characters of modulus 630, the interval family starting points in [1e5, 1e7], H1 (RH up to height 150, assumed; the finder searches only the critical line), and the averaged statistic. They do not predict individual intervals and are not a general theorem on conductor dependence.
