# Stage 6 protocol, version 3 (DRAFT, NOT FROZEN)

Status: no held-out observed values have been computed. Freezing requires the decisions in section 12 and recorded hashes.
Changes from v2 (this version): (g) zeros are computed with stage6/zeros_v2.py (boundary defect corrected); the completeness check C2 is replaced by an exact argument-principle count; (h) H1 is primary as an effect size with a cluster bootstrap over conductor strata, the sign-flip test is secondary; (i) all 8 real characters are included explicitly; (j) the feasibility decision is recorded. Changes from v1: (a) the pool is primitive characters, observed over primes not dividing their own conductor; (b) the pool spans several conductors, so the conductor-only predictor C is not degenerate; (c) cross-term share is defined; (d) H1 and H3 carry explicit limitations; (e) H2 is defined as a ratio band; (f) blinding is described as commitment-based partial blinding unless an independent party computes the observations.

## 1. Question
For primitive Dirichlet characters outside the development set, does the phase-resolved part of the zero-based prediction (cross terms between zeros) improve prediction of character-level prime-sum fluctuations, relative to diagonal zero energy alone, and relative to conductor alone?

## 2. Naming
Stage 5 labels S0 to S4 are not reused. Predictors are C, D, F; criteria are H1 to H4.

## 3. Object and observed statistic
For a primitive character chi of conductor d, with the prime-power sum J_chi(x) = sum over p^k <= x, p not dividing d, of chi(p)^k / k (k up to 26):
- Grid: 600 log-spaced x in [10^5, 10^7]; y = 10x.
- cnt_d(x) = number of primes p in (x, y] with p not dividing d.
- Observed: O_chi = mean over the grid of |J_chi(y) - J_chi(x)|^2 log x / cnt_d(x).
Only primes not dividing d enter, so the observed sum and the zero-based prediction (which uses the primitive L-function of conductor d) refer to the same object. This removes the imprimitive mismatch from Stage 5. Stage 5's frozen k <= 3 result was unaffected by it, and the full-sum change was at most 0.07 percent (diagnostics/imprimitive_check_1155.py).

## 4. Predictors
Zeros: all critical-line zeros of L(s, chi) for the primitive chi with |gamma| <= H, both conjugates. Primary H = 150. Stability check H = 100.
Delta_rho(x) = li((10x)^rho) - li(x^rho).
A(x) = y/log^2 y + x/log^2 x; B(x) = 2 sqrt(10) x / (log y log x); I0, I1 are the density-model integrals beyond height H for conductor d (frozen Stage 5 definitions).
Let M_F = grid-mean of |sum_{|gamma|<=H} Delta_rho(x)|^2 log x / cnt_d(x), M_D = grid-mean of sum_{|gamma|<=H} |Delta_rho(x)|^2 log x / cnt_d(x), and T = grid-mean of 2(A I0 - B I1) log x / cnt_d(x). Then:
- P_F = M_F + T (full, phase-resolved; equals the Stage 5 prediction with the count normalisation).
- P_D = M_D + T (diagonal only).
- P_C = exp(a + b log d), with a and b fitted on development characters only (section 5) and frozen. This is a predicted value of O, not of a ratio.
Cross-term share: s_chi = (M_F - M_D) / M_F. Also report the absolute difference M_F - M_D. Flag any character with M_F < 0.05, where the relative share is unstable.
F and D differ only by the cross terms; the zero set, tail T, normalisation, and prime set are identical.

## 5. Development and held-out pools
Development: primitive characters with conductor dividing 630 or 1155. Their observed values must be recomputed with the section-3 definition (primitive character, primes not dividing its conductor) before freezing, because the Stage 5 values were computed for imprimitive characters with the eligible-prime convention. Used only to fit C and to run the pilot.

Held-out pool: primitive characters whose conductor d satisfies d | 1365 and 13 | d. No development conductor is divisible by 13, so the pool is disjoint from development.
Pool size, computed by the formula prod(p - 2) for odd squarefree d, with exactly one real primitive character per conductor:
- d = 13: 11 characters, 6 classes; d = 39: 11, 6; d = 65: 33, 17; d = 91: 55, 28; d = 195: 33, 17; d = 273: 55, 28; d = 455: 165, 83; d = 1365: 165, 83.
- Total: 528 primitive characters, 268 classes up to complex conjugation.
Modulus criteria, adopted in v2 (not in v1): odd, squarefree, four distinct prime factors, larger than both development moduli. 1365 satisfies them; 945 = 3^3 * 5 * 7 does not.
Note: a single modulus, taken alone, gives all its primitive characters the same conductor, so the conductor-only comparison would be degenerate. The pool above avoids this.

## 6. Sample
Stratify by conductor (8 strata). Include the 8 real primitive characters explicitly, one per conductor. Select one representative per conjugate class from the 528 primitive records, but retain all 528 records in the data files so that the collapse is reversible and auditable.
Preferred: all 268 classes. Feasibility decision (timing, no prime data used): conductor 13 costs about 0.2 s and conductor 1365 about 37 s per character to height 150 (extrapolated from height 30). Scaling by phi(d) gives about 1.5 hours for all 268 classes, which is feasible in chunked runs. Fallback if the budget fails: a stratified subsample, n per stratum fixed at freeze and including the real characters, seed published.

## 7. Zero computation checks (any failure stops the protocol)
Zero routine: stage6/zeros_v2.py. The frozen Stage 5 routine has a boundary defect: it never accepts a zero within one grid step (0.02) of the cutoff H, because it tests only interior grid points. In Stage 5 this dropped one zero, at height 149.993899, for the character of conductor 55 (sample id 10). Its effect on the prediction is +7.2e-5 relative (diagnostics/boundary_fix_effect_id10.py). The corrected routine matches exact counts at height 30 for conductors 13 and 1365 (diagnostics/conj_band_check_and_v2_test.py). The frozen Stage 5 files are not edited.
C0: evaluator against a 30-digit reference at heights up to 145.
C1: independent reproduction of the zeros for two characters with a different starting grid.
C2 (replaces the Riemann-von Mangoldt count, which tolerates two missing zeros): exact argument-principle count of zeros in the rectangle sigma in [-0.1, 1.1], t in (delta, H]. Equality with the number of zeros found must hold exactly, with no tolerance, for every character certified. The argument count is exact only if the edges are sampled finely enough, so use step 0.005 and check that the count is an integer. Certify all 8 real characters and a stratified subset of the others; the rest rely on the corrected routine and C0 and C1.
C3: conjugate symmetry of the stored zeros, and the band check at H for both chi and conj(chi).
Assumption carried forward: RH holds up to height 150; these checks do not prove it.

## 8. Pre-registered decision rules
(Note on feasibility, section 6: the zero computation for all 268 classes to height 150 is estimated at about 1.5 hours of compute, extrapolated from timings at conductors 13 and 1365 and scaled by phi(d). Decision: compute all 268 classes if the chunked runs finish; otherwise fall back to the stratified subsample with the 8 real characters included, fixed before any prime statistic is computed.)
Per sampled class: R_M = O / P_M and e_M = log R_M, for M in {C, D, F}.
H1 (primary, effect size): Delta = e_D^2 - e_F^2 across sampled classes. Report the mean and median of Delta and the full distribution of d_chi = (log R_D)^2 - (log R_F)^2. Support requires the 95 percent cluster bootstrap interval for the mean of Delta, resampling conductor strata (8 strata; 10^4 resamples, fixed seed), to lie strictly above zero.
H1 secondary: one-sided paired sign-flip test (exact enumeration if n <= 20; otherwise 10^6 sign flips with a fixed seed), reported as descriptive.
Limitation: classes of one conductor share their prime set and zero data, and classes of different conductors share primes too. The sign-flip test assumes independence under the null, which does not hold exactly. The cluster bootstrap only resamples 8 strata, so its interval is also approximate. Neither result is independent evidence; both are reported with this caveat, and leave-one-stratum-out results are reported.
H2 (accuracy band): 0.95 <= R_F <= 1.05 for every sampled class. This is an all-class criterion.
H3 (conductor comparison): the same test on e_C^2 - e_F^2. The C model is log O_chi = a + b log d_chi, fitted by ordinary least squares on development characters (section 5) and frozen before held-out data are touched.
H4 (stability): H1 to H3 must give the same decisions at H = 100 and H = 150. The two sets are nested, so this is a stability check, not a replication.

Interpretation:
- H1 and H2 hold: phase-resolved zero information improves out-of-sample prediction at this scale.
- H1 fails and H2 holds: F is accurate, but cross terms are not needed.
- H2 fails: F is outside the band; no claim about either predictor.
- H3 fails: conductor alone matches or beats F; no claim that the spectrum adds information beyond conductor.
Not permitted after seeing held-out results: changing H, T, the band, the pool, the sample, the test, or the rules.

## 9. Pilot (development data, context only; not evidence for H1)
On modulus 1155 (Stage 5 sample, eligible-prime convention, Stage 5 normalisation): cross-term share median +0.94 percent (range -4.26 to +12.00 percent); D error median +1.20 percent (range -3.76 to +13.51); F error range -1.21 to +1.37 percent. Cross terms are roughly ten times the F error scale on development data. This motivates the held-out test; it does not establish H1.

## 10. Blinding and release
1. Compute the held-out zeros, then the P_F, P_D and P_C values, and publish their hashes before any observed computation.
2. Freeze the observed script and its hash, then run it once.
3. Commitment-based partial blinding applies if the same analyst computes both predictions and observations. Independent computation of the observations by another person gives stronger protection and is preferred.
4. The prime table is public, so the analyst could compute observations at any time. The commitment order is the only protection in the partial case; state this in the write-up.

## 11. Limitations
- The Stage 5 zero files carry the boundary defect described in section 7. Its effect on the frozen verdict is negligible (one zero, relative prediction change 7.2e-5 for sample id 10, whose ordering comparison with id 9 is checked in the audit), but the defect must be disclosed.
- Classes of one conductor share primes and zeros, so the effective sample size is smaller than the number of classes.
- Finite height 150; the tail is a density heuristic; RH to height 150 is assumed.
- Zero completeness rests on numerical search and count checks.
- One held-out prime (13) and one modulus; generalisation beyond these is untested.
- The observed statistic averages over x in [10^5, 10^7] only.

## 12. Freeze checklist (all required before the observed computation)
[ ] Pool and sample rule confirmed (section 5, 6); the 8 real characters included
[ ] Zero routine stage6/zeros_v2.py hashed; C2 exact argument counts recorded for the certified characters
[ ] Sample seed fixed; sample list hashed
[ ] Development observed values recomputed with the section-3 definition; C coefficients a, b frozen and hashed (the Stage 5 values are already reconciled: k <= 3 identical; full-sum change at most 0.068 percent)
[ ] Zero files for the sample produced and checked (C0 to C3); hashes recorded
[ ] Prediction script and P_F, P_D, P_C outputs hashed and committed
[ ] Observed script and decision script hashed
[ ] Tolerances and tests confirmed
[ ] Approval recorded
