# AUDIT RECORD: PILOT EVIDENCE (version 3; supersedes version 2)

Status. Indicative audit of the modulus-1155 pilot (18 canonical classes; 8 conductor pairs). Not Stage 6 evidence, not a criterion, not a decision. Predictions remain locked. Conductor 35 is not used as evidence. The reproduction record (version 1, section A) and the deduplication record (version 2, section 1) are unchanged.

Artefacts: THEORY_SENSITIVITY_v4.py and THEORY_SENSITIVITY_v4_OUTPUT.json (every analysis below is produced by this script from the pinned inputs); THEORY_AUDIT_v3.py (pair and pooled diagnostics); THEORY_INPUTS_pilot.tar.gz (pinned inputs and zero files).

## 1. Corrections to version 2
(a) Version 2 said that the classical standard error is conservative. That is not established. The classical, HC1 and jackknife standard errors make different assumptions, and their ordering at n = 8 says nothing about which is reliable. All three are reported below without ranking.
(b) Version 2 said that F-correct lies within each sensitivity interval. That holds for the bootstrap intervals only. The leave-one-out point estimates all lie below 1 (the largest is 0.9964). The statement is restated in section 4.
(c) The two sensitivity ranges quoted in conversation, 0.978 to 0.982 and 0.958 to 0.996, come from different analyses. Section 3 separates them.

## 2. Definitions (each analysis is named by its definition and is not interchangeable)
Pooled through-origin regression: e_F regressed on u across the 18 canonical classes. Beta = 1 + b.
Leave-one-class-out: the pooled regression refitted with one canonical class removed at a time.
Class-resampling bootstrap: 10,000 resamples of the 18 canonical classes with replacement, seed 20261213, no degenerate resamples skipped.
Within-conductor pair-difference regression: for each of the 8 conductors with two distinct non-conjugate characters, the difference of u and of e_F is regressed through the origin. Equivalent to the within-conductor estimator with residual degrees of freedom 8 minus 1 = 7.
Leave-one-pair-out: the pair-difference regression refitted with one conductor pair removed at a time.
Named drops: the pair-difference regression with conductors 105, 385, or both removed. These are chosen by name for inspection, not by a resampling rule, and are not leave-one-out.
Pair-resampling bootstrap: 10,000 resamples of the 8 conductor pairs with replacement, seed 20261213 plus 1, no degenerate resamples skipped.

## 3. Results
| Analysis | Beta | Range or interval |
|---|---|---|
| Pooled, 18 classes | 0.9709 | classical SE 0.0230; HC1 0.0254; jackknife 0.0303 |
| Pooled, leave-one-class-out | | 0.9583 to 0.9964 |
| Pooled, class-resampling bootstrap 95% | | 0.9230 to 1.0328 |
| Within conductor, 8 pairs | 0.9827 | classical SE 0.0412; HC1 0.0245; jackknife 0.0231 |
| Within conductor, leave-one-pair-out | | 0.9645 to 0.9964 |
| Within conductor, named drops: 105 / 385 / both | | 0.9798 / 0.9824 / 0.9775 |
| Within conductor, pair-resampling bootstrap 95% | | 0.9307 to 1.0528 |

## 4. What the intervals and ranges say
Every leave-one-out point estimate lies below 1; the largest is 0.9964 in the pooled analysis and 0.9964 in the within analysis. The point estimates are therefore consistently slightly below 1, and no single deletion brings them to 1.
The bootstrap intervals contain 1 in both analyses. Beta = 0 lies outside both bootstrap intervals and outside every sensitivity range.
With 8 clusters, the percentile bootstrap is unlikely to attain nominal coverage. Its intervals are reported as approximate, and they do not justify a claim that the true beta lies within them.
Conclusion: the pilot is consistent with beta near 1 and inconsistent with beta near 0. It is not a formal test.

## 5. Pair-level differences (within-conductor analysis)
| Conductor | Ids | d_u | d_e_F | Leverage | Studentised residual | Cook's distance | Leave-one-pair-out beta |
|---|---|---|---|---|---|---|---|
| 11 | 3,4 | +0.0370 | +0.0169 | 0.037 | +2.25 | 0.195 | 0.9645 |
| 21 | 5,6 | -0.0662 | +0.0079 | 0.119 | +0.91 | 0.112 | 0.9964 |
| 55 | 9,10 | +0.0690 | -0.0004 | 0.129 | +0.11 | 0.002 | 0.9810 |
| 77 | 11,12 | -0.0197 | +0.0053 | 0.010 | +0.63 | 0.004 | 0.9854 |
| 105 | 13,14 | -0.1153 | +0.0014 | 0.359 | -0.09 | 0.005 | 0.9798 |
| 165 | 15,16 | +0.0077 | +0.0062 | 0.002 | +0.80 | 0.001 | 0.9813 |
| 385 | 17,18 | +0.0947 | -0.0016 | 0.242 | +0.01 | 0.000 | 0.9824 |
| 1155 | 19,20 | +0.0616 | -0.0056 | 0.102 | -0.60 | 0.042 | 0.9911 |

Conductor 105 has the largest leverage (0.36) and a near-zero residual. Conductor 11 has the largest studentised residual (+2.25) and the largest Cook's distance among the pairs (0.195). Neither changes the conclusion.

## 6. Pooled classes: largest contributions and influence
The largest pooled Cook's distance is 1.23, for id 6 (conductor 21), with studentised residual -2.01. Removing it moves beta to 0.996.

## 7. The scale-free score r, reported under the required standard
Numerator: sum of e_F^2 over the 18 canonical classes = 0.0004903.
Denominator: sum of e_D^2 over the same classes = 0.047507.
r = 1 - numerator / denominator = 0.98968.
Largest share of the denominator: 0.338 (class id 17, conductor 385).
Leave-one-class-out range of r: 0.98441 to 0.99319.
Equal-conductor-weighted r (each conductor's classes share unit total weight): 0.98921.
Per-class contributions to the denominator are listed in THEORY_SENSITIVITY_v4_OUTPUT.json.

Reporting standard proposed for any future r (a reporting requirement, not a change to the frozen criteria): numerator and denominator separately; each class's contribution to the denominator; the largest share; the leave-one-class-out range; the equal-conductor-weighted value; the absolute mean Delta alongside r.

## 8. What is and is not established
Established, as indicative audit results: the pooled and within-conductor phase coefficients are near 1, with bootstrap intervals containing 1 and excluding 0; r is about 0.99 on the frozen weighting and on equal-conductor weighting; the denominator is concentrated in one class.
Not established: transfer to Stage 6; a formal test; the Stage 6 scale of E[e_D^2].

## 9. Status
The withdrawal of c = 0.05 stands pending director review. Criteria v1.2 is unchanged. G2 is not authorised.
