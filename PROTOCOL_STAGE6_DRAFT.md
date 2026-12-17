# Stage 6 protocol: does phase-resolved zero information improve out-of-sample prediction?

STATUS: DRAFT, NOT FROZEN. No held-out observed values have been computed. Freezing requires the decisions listed in section 12 and recorded SHA-256 hashes.

## 1. Question
For a held-out modulus, does the phase-resolved part of the zero-based prediction (the cross terms between zeros) predict character-level prime-sum fluctuations better than diagonal zero energy alone, and does it do so with accuracy within a declared band?

## 2. Naming and what changed from the earlier plan
Stage 5 labels S0 to S4 are not reused here. Predictors are C, D and F; criteria are H1 to H4.
The earlier plan's energy E(T) = sum 1/(1/4 + gamma^2) is not used. It has no x-dependence and so is not the matched no-interference baseline. The matched baseline is D below, which differs from F only by the cross terms.

## 3. Target and normalisation
Prime-power sum: J_chi(x) = sum over p^k <= x of chi(p)^k / k, over primes p not dividing q, with k up to 26 (all powers up to 10^8).
Grid: 600 log-spaced points x in [10^5, 10^7], y = 10x.
cnt(x) = number of eligible primes in (x, 10x].
Observed: O_chi = mean over the grid of |J_chi(y) - J_chi(x)|^2 * log x / cnt(x).
Predictions use the same cnt normalisation, so numerator and prediction share one denominator (this fixes the li/count mismatch found in the Stage 5 audit; the measured effect there was negligible).

## 4. Predictors
Zeros: all critical-line zeros rho = 1/2 + i gamma of the primitive character with |gamma| <= H, both conjugates. H = 150 (primary), H = 100 (stability check).
Delta_rho(x) = li((10x)^rho) - li(x^rho).
Tail term (frozen Stage 5 definition, with d the primitive conductor): T(x) = 2 (A(x) I0 - B(x) I1) log x / cnt(x), where I0, I1 are the density-model integrals beyond height H and A, B are the Stage 5 functions of x.

- F (full, phase-resolved): P_F = mean over grid of [ |sum_{|gamma|<=H} Delta_rho(x)|^2 log x / cnt(x) ] + mean of T(x).
- D (diagonal only): P_D = mean over grid of [ sum_{|gamma|<=H} |Delta_rho(x)|^2 log x / cnt(x) ] + mean of T(x).
- C (conductor only): log O_chi = a + b log d_chi, with (a, b) fitted by ordinary least squares on development characters only.

Difference F - D is exactly the cross-term contribution, i.e. the phase-resolved information.

## 5. Development data and held-out data
Development: moduli 630 and 1155 (observed values exist). Used only to fit C and to run the pilot in section 9.
Held-out: one new modulus q, not 30, 630 or 1155, whose observed values are not used for any choice before freezing.
Candidate (for your decision): q = 1365 = 3 * 5 * 7 * 13. Alternative: q = 945 = 3^3 * 5 * 7. Choose after a zero-computation timing test that does not involve observed prime sums.

## 6. Sample
20 distinct characters mod q, with no two complex conjugates in the sample.
Stratified by primitive conductor class: 2 characters from each of about 10 classes, drawn uniformly at random with a seed fixed in the frozen file (seed: TO BE FIXED AT FREEZE).
The draw is made before any observed computation.

## 7. Zero computation and checks (any failure stops the protocol)
C0: evaluator against a 30-digit reference at heights up to 145 (tolerance 1e-9 relative).
C1: independent reproduction of the zeros for two characters with a different starting grid.
C2: zero counts against the Riemann-von Mangoldt estimate, tolerance 2 (diagnostic: this does not certify completeness).
C3: conjugate symmetry of the stored zeros.
Assumption carried forward: RH holds up to height 150 (not proved by these checks).

## 8. Pre-registered decision rules
Per character: e_M = log(O / P_M) for M in {C, D, F}.
H1 (primary): Delta_chi = e_D^2 - e_F^2 over the 20 characters. Exact paired sign-flip test (enumerate all 2^20 sign assignments), one-sided, alpha = 0.05. H1 holds if the mean of Delta is positive and p < 0.05.
H2 (accuracy band): F is within plus or minus 5 percent of O for all 20 characters.
H3 (conductor comparison): the same paired sign-flip test on e_C^2 - e_F^2. H3 holds if F beats C.
H4 (stability): H1 to H3 must give the same decisions at H = 100 and H = 150.

Interpretation:
- H1 and H2 hold: phase-resolved zero information improves out-of-sample prediction at this scale.
- H1 fails and H2 holds: F is accurate, but the cross terms are not needed; diagonal energy suffices.
- H2 fails: F is outside the band; no claim about either predictor.
- H3 fails: conductor alone matches or beats F; no claim that the spectrum adds information beyond conductor.
Not permitted after seeing held-out results: changing H, the tail, the band, the sample, the test, or the decision rules.

## 9. Pilot on development data (context only, not evidence for H1)
From the modulus-1155 pilot (diagnostics/pilot_cross_terms_1155.py), using the Stage 5 li normalisation:
- Cross-term share of the full prediction: median +0.94 percent, range -4.26 to +12.00 percent.
- Diagonal-only error D against observed: median +1.20 percent, range -3.76 to +13.51 percent.
- Full-model error F against observed: range -1.21 to +1.37 percent.
So on development data the cross terms are about ten times larger than the F error scale. A 20-character held-out test therefore has a realistic chance of detecting the effect, if the effect generalises. The pilot is in-sample and does not establish H1.

## 10. Blinding and release
1. Compute and hash all predictions (P_F, P_D, P_C) for the sampled characters, and commit the hashes, before any observed computation.
2. Freeze the observed script with its hash; the observed computation then runs once.
3. Honest limit: the prime table is public, so the analyst could compute O at any time. The commitment order is the only protection. If a third party runs the observed computation, state that; otherwise state that the analyst ran it and that blinding is partial.

## 11. Limitations
- 20 characters share one prime set, so the effective sample size is smaller than 20.
- Finite height 150; tail model is a density heuristic; RH to height 150 is assumed.
- Zero completeness is established only by numerical search and count checks.
- One held-out modulus; generalisation to other moduli is untested.
- Observed statistic averaged over x in [10^5, 10^7] only.

## 12. Freeze checklist (all required before observed computation)
[ ] Modulus q chosen and recorded
[ ] Sample seed fixed; sample list hashed
[ ] Zero files for the sample produced and checked (C0 to C3); hashes recorded
[ ] Prediction script and output hashed
[ ] Observed script hashed
[ ] Decision code hashed
[ ] Approval recorded
