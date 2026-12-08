
# Audit additions (Stage 4c)

## Corrections to the summary
- S2 maximum |R150 - R100| on the subset {2, 8, 12, 16, 20} is 0.00052 (recomputed from stage4c_results.json). The value 0.00177 quoted in review is not reproduced from the file.
- Tail fraction T150/M150 ranges from 0.53% to 6.09% (not 1 to 5%). Largest for id 2 (6.09%), smallest for id 20 (0.53%).

## Observed-side independence (important)
The observed statistic O-bar is identical to Stage 4b for all 20 characters (difference 0.00e+00). The Stage 4b outputs had already been inspected.
Therefore S1, S2 and S3 in Stage 4c are a re-test of the same observed numbers against a new prediction (zeros to height 150 plus the density tail).
They are not an independent test on new prime data. The independent components are S0 (zeros and density model only) and the zeros to height 150.
The Stage 4c design was motivated by the tail-inclusive pattern seen in Stage 4b, which was itself a post hoc observation.

## Quadrature audit (tail integrals)
Methods compared for T150 on six characters (ids 1, 2, 10, 12, 18, 20): current split-then-infinite quad (G = 2000), G = 500, G = 5000, and a cosine-weighted integrator.
Maximum relative change in T150 across methods: 2.3e-3. Maximum change in R150: 1.2e-4. The warning is harmless for the result.
The cutoff G is a splitting point only: the integral is taken to infinity in every method.

## Pair-level ordering (S3)
| pair | d | P150 (min) | P150 (max) | predicted sign | O-bar (min) | O-bar (max) | observed sign | agree |
|---|---|---|---|---|---|---|---|---|
| (1,2) | 5 | 0.2453 | 0.2205 | -1 | 0.2443 | 0.2190 | -1 | yes |
| (3,4) | 7 | 0.2997 | 0.2453 | -1 | 0.3035 | 0.2458 | -1 | yes |
| (5,6) | 9 | 0.2743 | 0.2914 | +1 | 0.2765 | 0.2919 | +1 | yes |
| (7,8) | 15 | 0.3296 | 0.3553 | +1 | 0.3310 | 0.3548 | +1 | yes |
| (9,10) | 21 | 0.4282 | 1.0313 | +1 | 0.4277 | 1.0270 | +1 | yes |
| (11,12) | 35 | 0.7478 | 1.4491 | +1 | 0.7498 | 1.4352 | +1 | yes |
| (13,14) | 45 | 1.1096 | 1.1696 | +1 | 1.1098 | 1.1697 | +1 | yes |
| (15,16) | 63 | 1.5140 | 2.3221 | +1 | 1.5166 | 2.3285 | +1 | yes |
| (17,18) | 105 | 1.2415 | 2.8808 | +1 | 1.2374 | 2.8791 | +1 | yes |
| (19,20) | 315 | 1.8011 | 4.1091 | +1 | 1.7975 | 4.0834 | +1 | yes |

S3: 10 of 10 agree (threshold 8). PASS.

## Per-character S0
See STAGE4C_RESULTS.md and S0_results.json (all 20 pass; ratios 0.981 to 1.051).
