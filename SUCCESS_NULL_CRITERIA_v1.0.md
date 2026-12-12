# PREDECLARED SUCCESS AND NULL CRITERIA, VERSION 1.0 (DRAFT FOR DIRECTOR DECISION; NOT FROZEN)

Status: the structure is drafted. The numerical thresholds and the minimum-size rule are NOT selected by this draft. They are marked DECISION and must be completed by the research director, and this document must be countersigned, before any held-out prediction is generated or G2 is authorised. A completed version receives a new hash.

## 1. Relation to the frozen protocol
- The primary held-out test is the protocol v5 H1 rule (section E): the mean and median of Delta are positive, and the stratum-level mean of Delta is positive in at least 6 of 8 conductor strata. Its meaning is unchanged.
- This document fixes the decisions that the protocol leaves open: the weighting, the effect-size thresholds, the minimum-size rule and the interpretation of each outcome. It does not change H1 to H4.
- Delta = e_D^2 - e_F^2 per class, where e_M = log(O / P_M) on the held-out population.

## 2. Population and unit of analysis
- Held-out population: the 268 canonical conjugacy classes at H = 150 (audit records; each class is one observation). Conjugate pairs are not counted twice. The 8 real characters are self-conjugate and are counted once.
- Primary analysis population: classes with status VERIFIED at H = 150, following protocol v4. Verified: 245 of 268 classes, of which 8 are real characters. NOT VERIFIED classes are excluded from the primary analysis and reported.

## 3. Strata and class counts (from the audit records)
| Conductor stratum | Canonical classes | Verified | Not verified |
|---|---:|---:|---:|
| 13 | 6 | 6 | 0 |
| 39 | 6 | 6 | 0 |
| 65 | 17 | 17 | 0 |
| 91 | 28 | 26 | 2 |
| 195 | 17 | 16 | 1 |
| 273 | 28 | 27 | 1 |
| 455 | 83 | 72 | 11 |
| 1365 | 83 | 75 | 8 |

- The strata are very unequal: two conductors (455 and 1365) hold 83 classes each, while two others hold 6 and 6.

## 4. Weighting (DECISION D1 and D2)
- Primary weighting: equal weight per verified class. The primary statistics are the mean and the median of Delta over the verified classes.
- Under the protocol's stratum rule (6 of 8 strata), each stratum has one vote regardless of its size. A 6-class stratum therefore carries the same weight as an 83-class stratum. This is recorded as a known property, not a defect.
- DECISION D1: keep the stratum vote unweighted (as the protocol states), or weight it by verified class count.
- DECISION D2: minimum-size rule. Options: (a) no minimum; strata are reported and vote; (b) a stratum with fewer than k verified classes is reported but does not vote; k is to be stated; (c) the stratum rule is reported only for strata with at least k verified classes. The value of k is not selected here.

## 5. Effect size (DECISION D3 and D4)
- Absolute threshold: mean Delta over the verified classes must be at least delta_abs, in squared log-error units. DECISION D3: delta_abs = ________ (not selected).
- Relative threshold: d = mean(Delta) / sd(Delta) over the verified classes, the standardised effect. The threshold is d_min. DECISION D4: d_min = ________ (not selected).
- Success requires both thresholds (DECISION D5 may instead require only one; the draft requires both).
- The bootstrap over the 8 strata (protocol v5, section E) is informational. Its interval cannot change an outcome category.

## 6. Outcome categories (mutually exclusive; applied after the freeze, using only the pre-declared rules)
- Category A, advantage of F over D: the H1 stratum rule holds, the median Delta is positive, mean Delta >= delta_abs, and d >= d_min.
- Category C, F worse than D: mean Delta <= -delta_abs and d <= -d_min.
- Category B1, no practically meaningful advantage, with the stratum rule satisfied: the H1 stratum rule holds, but a threshold is not met.
- Category B2, no demonstrated advantage: any other case that is neither A nor C, including the H1 stratum rule failing.

## 7. Prospective interpretation
- A: evidence, in this held-out population and under this construction, that the phase cross terms add predictive information beyond the diagonal model. It is not a proof of the general claim, and it requires replication on a separate population before any stronger statement.
- B1 and B2: no demonstrated predictive advantage of the phase cross terms under this construction at this scale. This is not evidence that phase information is irrelevant, and it does not show that a different construction would fail.
- C: under this construction, the full phase-resolved model predicted worse than the diagonal model. This is evidence against the implemented F, not a verdict on the broader programme.
- Any outcome is reported in full, including the per-class Delta values, the stratum table with counts, the mean and median by stratum, and the calibrated variants. Exploratory analyses (including the conductor-35 work) are quarantined and cannot change a category or a threshold.

## 8. Prohibitions
- No threshold, stratum, weight, minimum-size rule, outcome category or interpretation may be changed after held-out predictions are generated, or after any held-out Delta is seen.
- No calibrated variant may be promoted to primary after the fact. The calibrated variants of addendum v1.4 remain secondary.
- A result that falls in any category is reported in that category. There is no post-hoc reclassification.

## 9. Director decisions (to be completed; each must be recorded)
- D1 Stratum vote unweighted or weighted: ________
- D2 Minimum-size rule and k: ________
- D3 delta_abs (squared log-error units): ________
- D4 d_min (standardised effect): ________
- D5 Joint or single threshold requirement: ________
- D6 Treatment of the 8 real characters in the primary analysis (equal weight per class, or reported separately): ________

## 10. Record
Director: ______________________   Date: __________   Version: 1.0 (completed)   Freeze hash (after completion): ______________________
