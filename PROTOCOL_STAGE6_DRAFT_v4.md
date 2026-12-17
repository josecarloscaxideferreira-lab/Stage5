# Stage 6 protocol, version 4 (DRAFT, NOT FROZEN)

Status: no held-out prime statistics have been computed. Freezing requires the items in section 12.
Changes from v3: (a) the completeness check is called an argument-principle count (numerical), not a certificate, and its numerical standard is stated; (b) completeness status is recorded per character, and the primary analysis uses only characters whose count was verified; (c) the development pool is defined explicitly (section 5); (d) H1 is a pre-declared descriptive consistency rule, and the bootstrap is an approximate uncertainty analysis; (e) per-stratum effects are reported; (f) the Stage 5 boundary omission is described precisely.

## 1. Question
For primitive Dirichlet characters outside the development pool, does including the phase-resolved cross terms between zeros improve prediction of character-level prime-sum fluctuations, relative to diagonal-only zero energy, and relative to conductor alone?

## 2. Naming
Stage 5 labels S0 to S4 are not reused. Predictors: C, D, F. Criteria: H1 to H4.

## 3. Object and observed statistic
For a primitive character chi of conductor d, with J_chi(x) = sum over p^k <= x, p not dividing d, of chi(p)^k / k (k up to 26):
- Grid: 600 log-spaced x in [10^5, 10^7]; y = 10x.
- cnt_d(x) = number of primes p in (x, y] not dividing d.
- O_chi = mean over the grid of |J_chi(y) - J_chi(x)|^2 log x / cnt_d(x).
The observed sum and the zero-based prediction refer to the same primitive L-function.

## 4. Predictors
Zeros: critical-line zeros of L(s, chi) for the primitive chi with 0 < t <= H, both conjugates. Primary H = 150; stability H = 100.
Delta_rho(x) = li((10x)^rho) - li(x^rho). A(x) = y/log^2 y + x/log^2 x; B(x) = 2 sqrt(10) x / (log y log x). I0, I1 are the density-model integrals beyond H (frozen Stage 5 definitions, with d the conductor).
M_F = grid-mean of |sum Delta_rho(x)|^2 log x / cnt_d(x); M_D = grid-mean of sum |Delta_rho(x)|^2 log x / cnt_d(x); T = grid-mean of 2(A I0 - B I1) log x / cnt_d(x).
- P_F = M_F + T (phase-resolved).
- P_D = M_D + T (diagonal only).
- P_C = exp(a + b log d), with a, b fitted on the development pool (section 5) and frozen.
Cross-term share s = (M_F - M_D) / M_F, with the absolute difference M_F - M_D also reported. Flag any character with M_F < 0.05.
F and D differ only by the cross terms.

## 5. Development pool (explicit definition; requires approval)
Development: primitive characters whose conductor d is a squarefree odd divisor of 1155 with d > 1: d in {3, 5, 7, 11, 15, 21, 33, 35, 55, 77, 105, 165, 231, 385, 1155} (15 conductors).
Primitive record counts are prod(p - 2) per conductor, giving 479 primitive records, which collapse to 247 classes (one real primitive character per conductor, 232 conjugate pairs). The count was checked by enumeration in code. The Stage 5 sample characters all belong to this pool.
Their observed values must be computed with the section-3 definition. The conductor-only model is fitted on these 247 classes.
Excluded from the C fit: the modulus-630 data (Stage 4c). Its conductors include even and non-squarefree moduli, which need a separate enumeration. It may serve as an additional check later, but it is not part of the frozen C fit.
Held-out pool (unchanged from v2 and v3): primitive characters with conductor d such that d | 1365 and 13 | d. No development conductor is divisible by 13, so the two pools are disjoint.
- Records: 528 primitive characters; classes: 268 (eight real characters, one per conductor; 260 conjugate pairs).
- Conductors: 13 (6 classes), 39 (6), 65 (17), 91 (28), 195 (17), 273 (28), 455 (83), 1365 (83).
All 528 records are retained in the data files; the analysis uses the 268 classes.
Modulus criteria for the held-out family: odd, squarefree, four distinct primes, larger than the development modulus 1155. 1365 satisfies them; 945 does not.

## 6. Sample and feasibility
Analysis set: all 268 held-out classes, including the 8 real characters. No seed is needed for the analysis set.
Feasibility (timings without prime data): about 37 s per conductor-1365 character and 0.2 s per conductor-13 character to height 150, scaled by phi(d), gives about 1.5 hours of zero computation for all 268 classes. Argument-principle counts to height 150 at step 0.02 are estimated at a similar cost to the zero computation, but this must be timed for conductor 1365 and the largest held-out conductors before the estimate is accepted. Only then is a total budget fixed.
If the budget fails, the fallback is a stratified subsample with n per stratum fixed at freeze, including all 8 real characters, with the seed published before any held-out prime statistic is computed.

## 7. Zero computation and completeness status
Zero routine: stage6/zeros_v2.py, which corrects the Stage 5 boundary defect (section 11). Numerical settings are frozen with the code hash.

Argument-principle count (numerical), not a certificate. For each character, count zeros of the completed L-function in the rectangle sigma in [-0.1, 1.1], t in [0.1, T_top] with T_top = H or slightly above (section 7 rule below), as (1/2 pi) times the change of arg along the boundary, with sampling step 0.02 on the edges (halved, and the count repeated, if the phase check below fails even after the top edge is moved). Numerical standard:
- the bottom edge is at t = 0.1; a character is NOT VERIFIED if its lowest zero lies at or below 0.1;
- the count must be within 0.05 of an integer;
- the largest phase change between consecutive samples must be below 0.5 rad. If it is not, the top edge is moved up in steps of 0.01 (at most 0.05 in total) to a height at least 0.02 from every zero found, and the count is repeated. The final top height and the maximum phase change are recorded for every character;
- the rectangle contains no trivial zeros or poles (the poles of the Gamma factor lie at t = 0 or sigma <= -1).
A minimum threshold on |Lambda| along the contour is not used: |Lambda| is small near any zero in proportion to its distance, so such a threshold does not measure contour quality. Tests at height 30 showed a top edge 0.008 from a zero gives a phase change of 1.1 rad with a count of 37.0000, and a top edge 0.03 from the zero gives 0.42 rad and a count of 36.997.
A count is "verified" when it is within the standard and equals the number of zeros found by zeros_v2 in (0.1, T_top]. This is numerical consistency, not a rigorous certificate. Rigorous certification would need interval arithmetic or a proved error bound on the contour integral, which is not part of this protocol.
Relation to the critical-line search: the argument count includes all zeros in the rectangle, while the search finds critical-line zeros only. Equality is consistent with no missed zero in the rectangle and no zero off the critical line there. It is not a proof of either, and it does not prove RH.

Per-character status is recorded as one of:
- VERIFIED: count verified under the standard.
- NOT VERIFIED: count not obtained or failed the standard.
The primary analysis uses VERIFIED characters only. Any character that fails is listed with its reason and reported in a sensitivity analysis. The rule is fixed here, before any held-out prime statistic is computed.
Checks C0 (evaluator against a 30-digit reference at heights up to 145) and C1 (independent zero reproduction for two characters with a different starting grid) also apply.

## 8. Pre-registered decision rules
Per class: R_M = O / P_M and e_M = log R_M, for M in {C, D, F}.
H1 (primary, descriptive): Delta = e_D^2 - e_F^2 over the VERIFIED classes. H1 is supported at this scale if all three hold:
(i) the mean of Delta is positive;
(ii) the median of Delta is positive;
(iii) the stratum-level mean of Delta is positive in at least 6 of the 8 conductor strata.
This is a pre-declared consistency rule, not a significance test. Report the full distribution of Delta, the mean and median by stratum (with the number of classes in each), and the stratum directions.
H1 uncertainty (approximate): a cluster bootstrap over the 8 strata (10^4 resamples, fixed seed), reported with its interval. With only 8 clusters, the interval is unstable and its coverage is unknown. It is reported for information and does not decide H1.
H1 secondary: one-sided paired sign-flip test on the VERIFIED classes (exact enumeration if n <= 20; otherwise 10^6 sign flips with a fixed seed). It assumes exchangeability under the null, which fails for classes that share primes and zeros. Reported as descriptive.
H2 (accuracy band): 0.95 <= R_F <= 1.05 for every VERIFIED class.
H3 (conductor comparison): the same rules applied to e_C^2 - e_F^2, with P_C from the frozen C model.
H4 (stability): H1 to H3 must give the same decisions at H = 100 and H = 150. The two zero sets are nested, so this checks stability, not replication.
Interpretation:
- H1 and H2 hold: phase-resolved information improves out-of-sample prediction at this scale.
- H1 fails and H2 holds: F is accurate, but the cross terms are not needed.
- H2 fails: F is outside the band; no claim about either predictor.
- H3 fails: conductor alone matches or beats F; no claim that the spectrum adds information beyond conductor.
Not permitted after seeing held-out results: changing H, T, the band, the pool, the verification standard, the test, or the rules.

## 9. Pilot (development data, context only)
Modulus-1155 pilot (diagnostics/pilot_cross_terms_1155.py): cross-term share median +0.94 percent (range -4.26 to +12.00); D error median +1.20 percent (range -3.76 to +13.51); F error range -1.21 to +1.37 percent. This motivates the held-out test; it is not evidence for H1.

## 10. Blinding and release
1. Compute the held-out zeros with the corrected routine, the argument counts, and the statuses; publish their hashes.
2. Compute and hash P_F, P_D and P_C for every class.
3. Only then compute the held-out observed statistics, once, with a frozen script and hash.
4. Preferred: a second analyst runs step 3 from the frozen hashes. Otherwise state that blinding is commitment-based and partial: the prime table is public, so the commitment order is the only protection.

## 11. Stage 5 record (precise statement)
The frozen Stage 5 zero routine has a boundary defect: it never accepts a zero within one grid step (0.02) of the cutoff H. The audit found one omission, a zero at height 149.993899 for sample id 10 (conductor 55, chi list). Adding it changes P150 by +7.2e-5 relative; the S3 ordering for pair (9,10) is unchanged; the frozen verdicts stand. The earlier completeness check C2 (Riemann-von Mangoldt count, tolerance 2) could not detect a single missing zero, so Stage 5 completeness was not established by that check. The frozen files are preserved unchanged, and the corrected sensitivity calculation is reported separately.

## 12. Freeze checklist (all required before any held-out prime statistic)
[ ] Development pool (section 5) approved; the C model fitted on its 247 classes with observed values recomputed under the primitive convention; a, b and the fitting code hashed
[ ] Held-out pool (528 records, 268 classes) enumerated and hashed
[ ] Zero routine stage6/zeros_v2.py and numerical settings hashed
[ ] Argument-principle counts run for all 268 classes; statuses VERIFIED / NOT VERIFIED recorded and hashed
[ ] Predictions P_F, P_D, P_C computed and hashed for all VERIFIED classes
[ ] Decision script and H1 consistency rule hashed
[ ] Bootstrap seed and any other seeds fixed and recorded
[ ] Blinding arrangement recorded (second analyst preferred)
[ ] Approval recorded
