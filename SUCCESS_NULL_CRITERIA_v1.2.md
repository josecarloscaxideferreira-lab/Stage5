# PREDECLARED SUCCESS AND NULL CRITERIA, VERSION 1.2 (DRAFT FOR DIRECTOR DECISION; NOT FROZEN)

Status: the structure is complete. Decisions D1, D2 and D6 are CLOSED because protocol v5 already fixes them. Decisions D3, D4 and D5 are OPEN: they are numerical or structural choices that only the research director can make. The draft selects no threshold. A completed version receives a new hash and must be frozen before any held-out prediction is generated or G2 is authorised.

## 1. Relation to protocol v5
- The H1 rule in protocol v5 (section E) is a pre-declared descriptive consistency rule. The protocol states that it is exploratory and is not a significance test. Version 1.0 of this document called it a primary test; that description is withdrawn.
- H1 holds at this scale if (i) the mean Delta is positive, (ii) the median Delta is positive, and (iii) at least 6 of the 8 conductor strata have a stratum mean Delta strictly greater than zero.
- The cluster bootstrap over the 8 strata and the sign-flip test are approximate and secondary. They cannot change an outcome category.
- Delta = e_D^2 - e_F^2 per class, where e_M = log(O / P_M).

## 2. Population and unit of analysis
- Held-out population: the 268 canonical conjugacy classes at H = 150 (audit records). Each class is one observation. Conjugate pairs are counted once.
- Primary population: the VERIFIED classes, following protocol v4 and v5. Verified: 245 of 268. All 8 real characters are VERIFIED and are included in the primary population.

## 3. Strata (audit records; the eight conductor strata of protocol v5)
| Conductor stratum | Canonical classes | Share of canonical | Verified | Share of verified | Vote in the 6-of-8 rule |
|---:|---:|---:|---:|---:|---:|
| 13 | 6 | 2.2% | 6 | 2.4% | 1/8 (12.5%) |
| 39 | 6 | 2.2% | 6 | 2.4% | 1/8 (12.5%) |
| 65 | 17 | 6.3% | 17 | 6.9% | 1/8 (12.5%) |
| 91 | 28 | 10.4% | 26 | 10.6% | 1/8 (12.5%) |
| 195 | 17 | 6.3% | 16 | 6.5% | 1/8 (12.5%) |
| 273 | 28 | 10.4% | 27 | 11.0% | 1/8 (12.5%) |
| 455 | 83 | 31.0% | 72 | 29.4% | 1/8 (12.5%) |
| 1365 | 83 | 31.0% | 75 | 30.6% | 1/8 (12.5%) |
| Total | 268 | 100% | 245 | 100% | 8 votes |

Every stratum casts exactly one of the eight votes, whatever its size. The two largest strata (455 and 1365) hold 62 percent of the canonical classes and 60 percent of the verified classes, but cast 2 of the 8 votes (25 percent). The 6-of-8 rule therefore depends on the six smaller strata as much as on the two large ones. This is a fixed property of protocol v5, reported here so that it is visible.

## 4. Closed decisions (fixed by protocol v5; these are not director choices)
- D1, weighting: each VERIFIED class has equal weight (protocol v5, weighting statement). Stratum votes are unweighted, as rule (iii) states. Weighting strata by class count would change H1 and is not permitted in the primary analysis. It may appear only as a labelled sensitivity analysis.
- D2, minimum size: no stratum is excluded from the vote. All 8 strata vote, and the two 6-class strata are included. A minimum-size rule would change the frozen 6-of-8 criterion and is not permitted in the primary analysis. Any such rule may appear only as a labelled sensitivity analysis.
- D6, real characters: all 8 real characters are VERIFIED and are in the primary population. Reporting them as a separate subgroup is permitted as a secondary analysis. Removing them, or replacing them, would change the population and is not permitted in the primary analysis.

## 5. Statistics (definitions fixed here)
- Over the VERIFIED classes, with equal weight, n = 245 for the primary analysis:
  - M = mean(Delta); median(Delta); and s = the sample standard deviation of Delta with divisor n - 1.
  - d = M / s, the standardised effect.
- If s = 0, d is undefined. The outcome is then U (undetermined), and no other category is assigned.
- Covariance diagnostics, reported with every result: var(Delta), var(e_D), var(e_F) and cov(e_D, e_F), each with divisor n - 1. The identity var(Delta) = var(e_D^2 - e_F^2) is reported for transparency; it is not used for classification.
- Stratum means, with the number of verified classes in each stratum, are reported for all 8 strata, including negative values.

## 6. Non-binding drafter's notes on D3 to D5 (recommendations only; not decisions; not frozen values)
- d_min (standardised effect): an initial range of 0.2 to 0.3 is a reasonable starting point; 0.5 would be a more conservative choice. These are recommendations for the director.
- delta_abs (absolute effect, squared log-error units): a pilot-derived scale is preferable if a dispersion estimate for Delta exists in the pilot record. The drafter has not located such an estimate in the Stage 5 record, so the absolute threshold would have to be justified prospectively, before any held-out Delta is seen.
- Requiring both thresholds (D5) is recommended, because it prevents success being declared on one scale alone.
- None of these notes selects a value. The director sets D3, D4 and D5 before any held-out prediction is generated.

## 6A. Open decisions (director)
- D3 delta_abs, the absolute threshold in squared log-error units: delta_abs = ________ (must be greater than zero)
- D4 d_min, the standardised threshold: d_min = ________ (must be greater than zero)
- D5 Joint or single requirement. The draft below assumes both thresholds apply. Confirm or change: ________

## 7. Outcome categories (exhaustive; disjoint; applied in this order after the freeze)
- A, F better by a meaningful margin: H1 holds, the median Delta is positive, M >= delta_abs, and d >= d_min.
- C, F worse by a meaningful margin: M <= -delta_abs and d <= -d_min.
- P, practically comparable: |M| < delta_abs and |d| < d_min. This is a predeclared practical-indifference band. It is not a statistical equivalence test, and it does not claim equivalence.
- B, F better on average but below the meaningful margin: M > 0, and the result is neither A nor P.
- D, F not better on average and not classified as worse: M <= 0, and the result is neither C nor P.
- U, undetermined: s = 0. Reported descriptively only.
Each result receives exactly one category. Because delta_abs and d_min are positive, the categories cannot overlap.

## 8. Prospective interpretation (fixed before any held-out Delta is computed)
- A: in this verified population and under this construction, the phase cross terms reduce prediction error beyond the diagonal model by at least the predeclared margin. Replication on a separate population is required before any stronger statement.
- B: F is better on average, but not by the predeclared margin. No practically meaningful advantage is demonstrated.
- P: no practically meaningful difference under the predeclared band. This does not establish equivalence.
- D: no demonstrated advantage, and F is not classified as worse.
- C: under this construction the full phase-resolved model predicts worse than the diagonal model. This is evidence against the implemented F only.
- U: no interpretation beyond the descriptive statistics.
- In every category, the result concerns the tested construction, the H = 150 height and H_eff rule, the chosen statistic and the verified population. It is not a proof that zero phases contain no predictive information in general. A null or negative result is reported as such, without reinterpretation.

## 9. Secondary analyses (labelled; cannot change a category)
- The three calibrated variants of addendum v1.4 (independent D, independent F, common shift).
- Weighting or size-restricted stratum votes, if run, are labelled sensitivity analyses. They do not replace the primary rule.
- The cluster bootstrap and the sign-flip test (approximate, informational).
- Exploratory analyses, including the conductor-35 work, are quarantined and cannot change a category, a threshold or an interpretation.

## 10. Prohibitions
- No threshold, stratum, weight, category or interpretation may be changed after held-out predictions are generated or after any held-out Delta is seen.
- No calibrated variant or sensitivity analysis may be promoted to primary after the fact.
- No result may be reclassified after the fact.

## 11. Record
Director: ______________________   Date: __________   Version: 1.2   Completed decisions D3, D4, D5 recorded: ________   Freeze hash (after completion): ______________________
