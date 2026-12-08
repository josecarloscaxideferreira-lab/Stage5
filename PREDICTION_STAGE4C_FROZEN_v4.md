# Stage 4c FROZEN protocol (v2). Frozen before any Stage 4c observed value is computed.
# Status: frozen; awaiting reviewer approval to run.

## 1. Hypotheses
H1 (RH up to height 150, for the 20 primitive L-functions and their conjugates): assumed. The zero finder searches only the critical line;
   off-line zeros would be undetected and would change every prediction.
H2 (explicit formula, leading order): S'(10x) - S'(x) = -sum over all nontrivial zeros rho of Delta_rho(x) + O(1).
H3 (density model above height 150): zeros with |gamma| > 150 are approximated by the density (1/2pi) log(d gamma / 2pi).
   Tested by S0 on the block (100, 150] using measured zeros only.

## 2. Definitions (unchanged from Stage 4b)
Characters: the frozen 20 (ids 1-20 in FROZEN_SELECTION_630.md). Conjugates are paired zero sets, not independent observations.
S'(x) = S(x) + (1/2) sum_{p<=sqrt x, p>7} chi(p)^2 + (1/3) sum_{p<=x^(1/3), p>7} chi(p)^3, with S(x) = sum_{7<p<=x} chi(p).
Grid: 600 points log-spaced over [1e5, 1e7], endpoints included, equal weights.
Observed: O(x) = |S'(10x) - S'(x)|^2 log x / pi(x,10x], pi counting primes p > 7. O-bar = mean over the grid.
Zero convention: both signs, multiplicities counted; negative ordinates are the conjugates of the positive ordinates of conj(chi*).

## 3. Diagonal weights, normalisation, Delta
den(x) = li(10x) - li(x).
Delta_rho(x) = li((10x)^rho) - li(x^rho), evaluated as the difference of asymptotic series e^w/w * sum_k k!/w^k
   at w = rho log(10x) and w = rho log x, truncated at the smallest term. Verified against numerical integration of the exact
   integral (about 5e-11 relative for the tested cases).
Per-zero diagonal weight at x: |Delta_rho(x)|^2 log x / den(x). Diagonal weight W_rho = grid mean of this quantity.

## 4. Predictions
Explicit zeros to H: M_H = grid mean of |sum over |gamma| <= H of Delta_rho(x)|^2 log x / den(x). This includes finite-grid cross terms.
   Diagonal D_H = sum over |gamma| <= H of W_rho. Cross C_H = M_H - D_H.
Tail beyond H (density model, H3):
   T_H = grid mean of 2 * integral from H to infinity of dens(g) [A(x) - B(x) cos(g L)] / (1/4 + g^2) dg * log x / den(x),
   dens(g) = (1/2pi) log(d g / 2pi), L = log 10, A(x) = 10x/log^2(10x) + x/log^2 x, B(x) = 2 sqrt(10) x / (log(10x) log x).
   Integration: adaptive quadrature over [H, 2000] split into 400 subintervals, plus quadrature to infinity for the remainder.
   This is the endpoint-interference form: the 1/|rho|^2 factor is included through 1/(1/4 + g^2).
Inclusive prediction P_H = M_H + T_H.

## 5. Ratios
R_150 = O-bar / (M_150 + T_150)   [PRIMARY]
R_100 = O-bar / (M_100 + T_100)   [for S2]
R_150^excl = O-bar / M_150         [descriptive only]
Secondary normalisation (descriptive): den_alt(x) = 10x/log(10x) - x/log x, reported alongside.

## 6. Pass criteria (all frozen)
S0 (tail-model test, zeros only, no observed prime sums): for each character c, with the block (100, 150] of zeros (both signs):
   W_block(c) = grid mean of sum over 100 < |gamma| <= 150 of |Delta_rho(x)|^2 log x / den(x)  [measured diagonal];
   W_dens(c)  = grid mean of 2 * integral from 100 to 150 of dens(g)[A(x)-B(x)cos(gL)]/(1/4+g^2) dg * log x / den(x)  [density model];
   S0(c) = W_block(c) / W_dens(c). Pass per character if 0.90 <= S0(c) <= 1.10. S0 passes only if all 20 pass.
   Reported for every character. The pooled ratio is reported as descriptive only.
S1 (primary scale): R_150 for each of the 20. Pass if 0.95 <= R_150 <= 1.05 for ALL 20.
   Secondary (reported, not a criterion): count within 0.97 to 1.03.
S2 (convergence): for the subset {2, 8, 12, 16, 20}: |R_150 - R_100| < 0.02 (absolute difference). Pass only if all five pass.
S3 (ordering): for the 10 frozen pairs (1,2), (3,4), ..., (19,20), using P_150 = M_150 + T_150 for predictions:
   sign of P_150(max) - P_150(min) must equal sign of O-bar(max) - O-bar(min). Pass if at least 8 of 10.
Overall: pass if and only if S0, S1, S2 and S3 all pass. Each test is reported individually, including failures. Strong results on one test do not offset failures on another.

## 7. Diagnostic S4 (derivation-based prediction, not an overall criterion)
Derivation. With O = M_H + T_H + E, the tail-excluded ratio satisfies R^excl_H = 1 + (T_H + E)/M_H, so any residual conductor trend
   in R^excl_H is expected to track the tail fraction T_H/M_H if E is small. Using dens(g) = (1/2pi)(Lambda + log(g/2pi)) with
   Lambda = log d, the tail is affine in Lambda: T_H = c_1(x) Lambda + c_0(x), with c_1 > 0 because A(x) - B(x) cos(gL) > 0.
   The head M_H is measured from zeros, so the ratio T_H/M_H is a ratio of affine functions of Lambda only if the head is also affine.
   The density model therefore fixes the sign of the tail (positive) and its linear dependence on Lambda, but not, by itself,
   the monotone direction of the tail fraction. That direction depends on the measured head.
Prediction S4: across the 20 characters, Spearman correlation of T_150/M_150 with log d is negative (tail fraction decreases with conductor),
   matching the sign of the tail-excluded residual trend in Stage 4b (correlation -0.89 with log(ratio)).
   Reported with its p-value. Not an overall pass criterion. This is a prediction-side diagnostic and uses no observed prime sums.
Small conductors (d = 5, 7, 9): the density head is not used. The tail begins at height 150, where the density is positive for all d >= 3,
   and the zero contributions up to 150 are measured directly, so no negative-density head arises.

## 8. Pre-run checks (prediction side only; run before the observed computation)
C1: zeros up to height 100 recomputed with the validated finder agree with the stored zeros to 1e-9 for every character.
C2: zero counts up to heights 100 and 150 agree with the Riemann-von Mangoldt estimate to within one zero for every character.
Failure of C1 or C2 is reported. No character is excluded. The protocol is not changed.

## 9. Limitations (to accompany any report)
- The 20 characters were selected by Stage 1 contributions. They are a diagnostic sample, not a random sample of 143.
- H1 is assumed. H3 is a model. The tail's accuracy is not established by S1; S0 is the test of H3.
- A pass tests a family of intervals, averaged over starting points. It does not predict individual intervals.
- The li versus x/log x tension from Stage 2 is unresolved; both normalisations are reported, and the li version is primary.
- Changing any threshold, subset, pair, grid, tail rule, or normalisation after seeing observed values is a deviation and must be reported as one.

## 10. Definitions added in v3 (clarification only; thresholds, subsets, pairs, grid and rules are unchanged from v2)
D1. Endpoint factors. With L = log 10, dens(g) = (1/2 pi) log(d g / 2 pi), and for x in the grid:
    A(x) = 10x / log^2(10x) + x / log^2(x),      B(x) = 2 sqrt(10) x / (log(10x) * log x).
    Derivation (leading order, li(z) ~ z/log z): |li((10x)^rho)|^2 ~ 10x/(|rho|^2 log^2(10x)); |li(x^rho)|^2 ~ x/(|rho|^2 log^2 x);
    cross term -2 Re[li((10x)^rho) conj(li(x^rho))] ~ -2 sqrt(10) x cos(gamma L)/(|rho|^2 log(10x) log x). Since |rho|^2 = 1/4 + gamma^2,
    |Delta_rho(x)|^2 ~ [A(x) - B(x) cos(gamma L)] / (1/4 + gamma^2). The 1/|rho|^2 factor is 1/(1/4 + gamma^2).
    Accuracy: verified against the exact difference to 8.6e-4 relative at gamma = 14.1 and 1.1e-5 at gamma = 60, x = 1e6.
D2. Zero-count convention. Explicit zeros are the zeros with 0 < gamma <= H of chi* and of conj(chi*), each counted with multiplicity.
    The total over both signs is the sum of the two positive-ordinate counts. Multiplicity 1 is assumed; a double zero would be missed.
D3. Character-specific count formula. For the primitive character chi* of conductor d with parity a (a = 0 if chi*(-1) = 1, a = 1 otherwise):
    theta_chi(T) = (T/2) log(d/pi) + Im log Gamma((a + 1/2 + iT)/2),
    N_chi(T) = theta_chi(T)/pi + 1, and the number of zeros with 0 < gamma <= T equals N_chi(T) + S(T,chi), with S(T,chi) = (1/pi) arg L(1/2 + iT, chi*) (arg defined by continuous variation).
    Validation tolerance (pre-registered): |count(0 < gamma <= T) - N_chi(T)| <= 2 at T = 100 and T = 150 for every character and its conjugate.
    The main term of N_chi(T) agrees with the Riemann-von Mangoldt leading term (T/2pi) log(dT/2pi e). The formula is character-specific through d and a.
D4. Off-line zeros. The count checks compare critical-line zeros with N_chi(T). They are consistent with RH only if the discrepancy S(T,chi) is
    within the tolerance. Agreement is a necessary check, not a proof that all zeros lie on the critical line. An off-line zero pair would
    show as a deficit only if it exceeded the tolerance.

version: v3 (definitional clarification; supersedes v2 for definitions only)

## 11. v4 amendment (formula only; approved for the corrected C2 check only)
Log: v2 (frozen) -> v3 (definitions added) -> v4 (this section). Thresholds, grid, subsets, pairs and pass rules unchanged.
Change: the spurious "+1" (the pole term of zeta(s) at s = 1) is removed from the count formula.
Definitions (v4, binding for C2):
  chi* : primitive character of conductor d attached to the mod-630 character (j,k,l), as built by primitive_vals in zerofind.py.
  a    : parity, a = 0 if chi*(d-1) = 1, else a = 1.
  L(s,chi*) is entire (chi* nonprincipal), so no pole term appears.
  theta_chi(T) = (T/2) * log(d/pi) + Im Log Gamma((a + 1/2 + i T)/2), where Log Gamma is the principal branch (scipy.special.loggamma).
     The argument has real part (a + 1/2)/2 in {1/4, 3/4} > 0, so the principal branch is continuous in T; continuity is checked numerically.
  N_chi(T) = theta_chi(T) / pi.
  S(T,chi) = count(0 < gamma <= T) - N_chi(T) = (1/pi) arg L(1/2 + iT, chi*), arg by continuous variation from s = 2 along 2 + i t to 1/2 + iT.
  C2 pass rule (unchanged): |S(T,chi)| <= 2 for T in {100, 150}, for every character chi* and conj(chi*), 80 checks in total.
Relation to v3: N_v4 = N_v3 - 1 exactly, so S_v4 = S_v3 + 1 for every check. The v4 verdict is therefore algebraically determined by the
  v3 counts and is not independent evidence. Both verdicts are retained.
Applicability: zeros150/ were generated by zerofind.zeros_upto applied to primitive_vals output; d and parity are checked against primitive_vals below.
