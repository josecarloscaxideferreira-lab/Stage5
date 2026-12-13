# AUDIT RECORD: PILOT EVIDENCE, PAIR-LEVEL CHECKS (version 2; supersedes version 1 for the three questions below)

Status. Indicative audit of the modulus-1155 pilot (Stage 5 inputs). Not Stage 6 evidence, not a criterion, not a decision. Predictions remain locked. Conductor 35 is not used as evidence. Reproduction of the pilot output is recorded in version 1, section A and is unchanged.

Artefacts: THEORY_AUDIT_v3.py (pinned inputs, SHA-256 checked before use), THEORY_AUDIT_v3_OUTPUT.json, THEORY_NOTE_CROSS_ZERO_v2.md, and the pinned inputs archive THEORY_INPUTS_pilot.tar.gz (pilot output, pilot script, the 20 zero files, and the input hashes).

## 1. Deduplication
Test. For each conductor's two records, the zero lists were compared under the exact conjugation relation: a conjugate pair satisfies chi_a zeros equal to conj_b zeros and chi_b zeros equal to conj_a zeros, to 1e-12.
- Conductor 5, ids 1 and 2: conjugate pair. Maximum difference in the stored values 1.3e-15.
- Conductor 35, ids 7 and 8: conjugate pair. Maximum difference in the stored values 4.1e-14.
- The other eight conductors: not conjugate pairs. Their values differ substantially.
The two conjugate duplicates are therefore duplicate representations of one class, identical up to floating-point error. They are not two draws of the same character, and they are not a different class. The canonical representative rule used (keep the lower id) is immaterial, because the two members agree to machine precision. This is also a real-data check of class invariance under the correct convention: a conjugate pair gives the same values, which a union-type convention error would not.

Result: 18 canonical classes. No conjugate pair is counted twice. Only two conjugate pairs exist among the 20 records.

## 2. Regression: exact specification and standard errors
Protocol-consistent test. Regress e_F on u, where u = e_D - e_F = log(P_F / P_D) exactly and e_M = log(O / P_M). Under the parametrisation e_F = (beta - 1) u + eps, the phase coefficient is beta = 1 + b, where b is the slope. F-correct: beta = 1. D-correct: beta = 0.

Pooled (18 canonical classes). Through-origin least squares: b = sum(u e_F) / sum(u^2). Classical standard error: s / sqrt(sum u^2), with s^2 = sum(residual^2) / (n - 1), so 17 residual degrees of freedom. Robust standard error (HC1): sqrt(sum(u^2 residual^2)) / sum(u^2) times sqrt(n / (n - 1)). Jackknife over classes. Bootstrap: 10,000 class resamples with seed 20261213.
Intercept. Including an intercept changes b only in the third decimal (deduplicated: -0.0305 with an intercept, -0.0291 without).

Within conductor (8 distinct, non-conjugate pairs). Two-point centring: the within-conductor slope equals the through-origin slope of the pair differences (d_e_F on d_u). The residual degrees of freedom are 7, which equals 8 groups minus 1, consistent with the within-estimator. The classical standard error from pair residuals is conservative when the pairs differ in leverage; the HC1 and jackknife values are the more trustworthy guides at n = 8.

## 3. Results
| Analysis | b | beta = 1 + b | Classical SE | HC1 SE | Jackknife SE | Bootstrap 95% interval for beta |
|---|---|---|---|---|---|---|
| Pooled, 18 classes | -0.0291 | 0.971 | 0.023 | 0.025 | 0.030 | 0.923 to 1.033 |
| Within conductor, 8 pairs | -0.0173 | 0.983 | 0.041 | 0.025 | 0.023 | 0.931 to 1.052 |

F-correct (beta = 1) lies inside both bootstrap intervals. D-correct (beta = 0) lies far outside both. The pilot is consistent with F-correct. This is an indicative result from 18 classes and 8 pairs, not a formal test of transfer.

## 4. Pair-level and class-level diagnostics
Within-conductor pairs: leverage ranges from 0.002 to 0.36. Conductor 105 has the largest leverage (0.36) but a small studentised residual (-0.09). Conductor 11 has the largest studentised residual (+2.25) and Cook's distance 0.195. Dropping conductor 105, 385, or both moves beta to 0.980, 0.982 and 0.978. Leave-one-pair-out beta lies between 0.964 and 0.996. No single pair drives the conclusion.

Pooled classes: the largest Cook's distance is 1.23, for id 6 (conductor 21), with studentised residual -2.01. Dropping it moves beta to 0.996, toward F-correct, so it does not weaken the reading. The largest leverage is 0.32, for id 17 (conductor 385). Dropping it moves beta to 0.958. Leave-one-class-out beta lies between 0.958 and 0.996.

Summary. Beta is stable across all single-pair and single-class deletions, and F-correct lies within each interval.

## 5. The scale-free score r
Exact definition used: r = 1 - sum(e_F^2) / sum(e_D^2), over the 18 canonical classes, with e_M = log(O / P_M), equal weight per class. The sum form and the mean form are identical on the canonical set, since each uses the same class count.
- r on canonical classes, log residuals: 0.98968.
- r on canonical classes, relative errors: 0.99054.
- r on the 20 raw records, log residuals: 0.98921. The raw figure double-counts the two conjugate classes and is not the frozen-weighted value.
- Mean Delta on canonical classes: 0.0026121, which is 0.390 times delta_abs.

Frozen-definition match. Equal class weight per canonical class (D1): yes. Log residuals: yes. Conjugate double counting: none. Stratum aggregation: not computed here, since the pilot conductors are not the frozen eight strata. Conductor-level mean Delta is positive for all 10 pilot conductors, which is descriptive only.

Sensitivity of r. Leave-one-class-out r lies between 0.9844 and 0.9932. The minimum comes from dropping id 17 (conductor 385), which carries 33.8 percent of the sum of e_D^2. So r is stable within that range, but its denominator is dominated by one class. Any prospective specification of r needs an explicit rule for this kind of concentration, for example a requirement to report the leave-one-class-out range alongside r.

## 6. Reproducibility distinction
In this environment, the unchanged pilot script reproduces the stored output exactly (version 1, section A). An independent reviewer needs the 39 MB prime table, hash 453996101ad083bfdf5f0e14f428710950b303d9ff9516c6b942d99c622b309b, which is referenced by hash and is not included in the archive. The frozen predictions, observed values, zero files and script are included or hashed. This is a successful reproduction in the available environment, not yet a portable reproduction by an independent reviewer.

## 7. What is established and what is not
Established, as indicative audit results on the pilot: the exact identity Delta = u^2 + 2 u e_F (to 2e-18); that the two repeated records are conjugate pairs; that the pooled and within-conductor phase coefficients lie near 1 with F-correct inside their intervals; that r is about 0.99 on the frozen weighting, with the sensitivity above.

Not established: transfer to Stage 6; any formal significance test (the intervals are approximate at n = 18 and n = 8); the Stage 6 scale of E[e_D^2], which determines whether criterion A can be met; the stratum behaviour of r on the frozen eight strata.

## 8. Status
The withdrawal of c = 0.05 stands pending director review. Criteria v1.2 is unchanged. G2 is not authorised.
