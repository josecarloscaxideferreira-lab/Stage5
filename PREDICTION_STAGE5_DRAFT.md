# Stage 5 protocol (DRAFT v1, for review and freezing). Observed prime-sum data for the new modulus must not be computed until release.

## 0. Purpose and status
Stage 5 is the first test on a modulus whose prime-sum data has not been examined. It tests whether the Stage 4c tail-inclusive zero model predicts the
conductor-related pattern in new data. Stage 4c observed values were already examined in Stage 4b, so Stage 4c is a prediction check, not an independent test.

## 1. Modulus
q = 1155 = 3 * 5 * 7 * 11, phi(q) = 480, nonprincipal characters 479. Conductor classes d = d3 * d5 * d7 * d11 with
d3 in {1, 3}, d5 in {1, 5}, d7 in {1, 7}, d11 in {1, 11}; 15 nonprincipal classes.
Prime set for all sums: primes p with p not dividing 1155. This includes p = 2 (2 does not divide 1155), which differs from Stage 4c (modulus 630 excluded 2).
Prime-power corrections use the same prime set: S'(x) = S(x) + (1/2) sum_{p <= sqrt x} chi(p)^2 + (1/3) sum_{p <= x^(1/3)} chi(p)^3, with S(x) = sum_{p <= x} chi(p).

## 2. Character sample (frozen rule; uses no prime-sum data and no zero data)
Conductor classes C = {5, 11, 21, 35, 55, 77, 105, 165, 385, 1155}, which span conductors from 5 to 1155.
For each class, two members are drawn uniformly at random without replacement, using numpy.random.default_rng(20261208), with classes processed in the order listed.
This gives 20 characters. Each character's conjugate is kept as a paired zero set.
Note: unlike Stage 4c, the sample is not selected by contribution. It is a stratified random sample, so within-class contrasts are not chosen for extremeness.
The 10 class pairs are the two drawn members of each class; these are the S3 pairs.
S2 subset: the first drawn member of each of the classes 5, 35, 77, 165, 1155 (five characters).

## 3. Zero computation and primitive characters
For each sampled character chi = (j3, k5, l7, e11), the primitive character chi* has conductor d (product of the local conductors that are nontrivial)
and parity a = 0 if chi*(d-1) = 1, else a = 1. Local primitive components use generators 2 mod 3, 2 mod 5, 3 mod 7, 2 mod 11.
Zeros are computed by the Stage 4c zero finder generalised to the local structure above (fast Hurwitz-zeta evaluator; complex-safe minimum search and Newton refinement).
Zeros are computed for chi* and conj(chi*) with 0 < gamma <= 150.

## 4. Pre-computation checks (no prime-sum data)
C0 (evaluator): Hurwitz-zeta and L-function evaluations at heights up to 150 with Euler-Maclaurin N = 150 agree with mpmath to 1e-10 relative at 5 test points.
C1 (reproducibility): recomputing zeros through height 100 for every sampled character gives identical results (repeat run).
C2 (count formula, v4 definitions with d and a for the new characters): |S(T, chi)| <= 2 at T = 100 and T = 150 for every character and conjugate, where
   N_chi(T) = theta_chi(T)/pi with theta_chi(T) = (T/2) log(d/pi) + Im Log Gamma((a + 1/2 + iT)/2), and S = count - N_chi(T).
Failures are recorded. No thresholds change after C0-C2. The v3 to v4 history of Stage 4c stays on record and is not rewritten.

## 5. Prediction definitions (identical to Stage 4c v4, with d = conductor of the sampled character)
Grid: 600 log-spaced points x_k over [1e5, 1e7], endpoints included, equal weights.
den(x) = li(10x) - li(x). Delta_rho(x) = li((10x)^rho) - li(x^rho), asymptotic difference, rho = 1/2 + i gamma, both signs, zeros of chi* and of conj(chi*) with |gamma| <= H.
M_H = grid mean of |sum over |gamma| <= H of Delta_rho(x)|^2 log x / den(x).
T_H = grid mean of 2 * integral from H to infinity of dens(g) [A(x) - B(x) cos(g L)] / (1/4 + g^2) dg * log x / den(x),
   with L = log 10, dens(g) = (1/2 pi) log(d g / 2 pi), A(x) = 10x/log^2(10x) + x/log^2 x, B(x) = 2 sqrt(10) x/(log(10x) log x).
   Integration: split [H, 2000] into 400 subintervals, plus quadrature to infinity.
P_H = M_H + T_H. Primary: H = 150.

## 6. Observed statistic (locked until release)
O(x) = |S'(10x) - S'(x)|^2 log x / pi(x, 10x], with pi counting primes p not dividing 1155 in (x, 10x]. O-bar = grid mean.

## 7. Tests (thresholds frozen now)
S0 (zeros and density model only; computed before release): for each character, W_block/W_dens over zeros with 100 < |gamma| <= 150, both signs,
   with the same definitions as Stage 4c S0. Pass if 0.90 <= S0 <= 1.10 for ALL 20 characters.
S1 (scale): R_150 = O-bar / P_150 in [0.95, 1.05] for ALL 20 characters.
S2 (convergence): for the 5-character subset, |R_150 - R_100| < 0.02 (absolute), with R_100 = O-bar / (M_100 + T_100).
S3 (ordering): for the 10 class pairs, sign(P_150(second) - P_150(first)) equals sign(O-bar(second) - O-bar(first)) in at least 8 of 10.
S4 (diagnostic only): Spearman correlation of T_150/M_150 with log d across the 20 characters, expected negative. Not an overall criterion.
Overall: pass iff S0, S1, S2 and S3 all pass. Report each test individually, including failures, and report tail-excluded (O-bar/M_150) and tail-inclusive ratios separately.

## 8. Blinding and release procedure
B1. Freeze this protocol (checksum recorded) and the analysis code (file and checksum recorded).
B2. Compute zeros, C0-C2 and all predictions (M_H, T_H, P_H, S0) from zeros and the grid only. Record a prediction file and its checksum.
B3. Commit to the predictions: the reviewer or a third party holds the prediction checksum before any observed computation.
B4. Observed prime-sum statistics are computed only after release. The analyst does not look at observed values before release.
    Preferred: a third party holds the observed results and releases them after B1-B3 are confirmed.
B5. After release, compute O-bar and tests S1-S3 and report.
Any deviation from B1-B5, or any change to thresholds, subsets, pairs, grid, tail model or normalisation after B1, is reported as a deviation.

## 9. Limitations
- A new modulus with a different local structure (includes 2; conductors up to 1155) is a generalisation test, not a repeat of 630.
- The sample is random within classes; it is representative of within-class variation but small (20 characters).
- H1 (RH up to height 150) is assumed; the zero finder detects critical-line zeros only. C2 is a necessary consistency check, not a proof.
- The tail model is the density approximation; S0 tests it on zeros in (100, 150].
- Stage 5 tests a family of intervals averaged over starting points. It does not predict individual intervals and is not a general theorem.
- Computational cost: zeros for conductors up to 1155 are the heaviest computation so far, and will be run in several calls.
