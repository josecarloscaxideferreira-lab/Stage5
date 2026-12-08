# Stage 4b, revised DRAFT (v2): ensemble-averaged corrected interval statistic
# STATUS: NOT FROZEN. For review. No observed values for Stage 4b have been computed.

## 0. What changed from the draft
- The prediction is now the exact finite-window mean over the observed grid, cross terms included. The "diagonal only" claim is withdrawn.
- The Riemann hypothesis for the 20 L-functions up to the height used is an explicit hypothesis (Section 1).
- Normalisation: the theory-derived denominator li(10x) - li(x) is separated from the observed exact count pi(10x) - pi(x). The 5-8 per cent figure is replaced by a named, fixed comparison (Section 4).
- Tail, averaging, convergence and zero convention are written out (Sections 3, 5, 6).

## 1. Hypotheses
H1 (Riemann hypothesis for the relevant L-functions, up to height 100): all nontrivial zeros of L(s, chi*) and of its conjugate with
   |gamma| <= 100 have real part 1/2. This is assumed, not verified. Our zero finder searches only the critical line, so it cannot detect
   off-line zeros. Any off-line zero would change the prediction.
H2 (explicit formula, leading order): for y > x > 1, S'(y) - S'(x) = - sum over all nontrivial zeros rho of [li(y^rho) - li(x^rho)] + O(1),
   with the convention in Section 2.

## 2. Definitions (frozen if approved)
Characters: the 20 frozen characters, unchanged. Conjugates are kept as paired zero sets and are not counted as independent observations.
Corrected prime sum: S'(x) = S(x) + (1/2) sum over primes p <= sqrt(x), p > 7, of chi(p)^2 + (1/3) sum over primes p <= x^(1/3), p > 7, of chi(p)^3,
   where S(x) = sum over primes 7 < p <= x of chi(p), and chi is the mod-630 character (j,k,l). No other prime-power terms are included.
Zero convention: sum over zeros rho of L(s, chi*) with multiplicity. The zeros with positive ordinate are those of chi*; the zeros with negative
   ordinate are the conjugates of the positive ordinates of conj(chi*). Both signs are included.
Grid: 600 points x_k, log-spaced in [1e5, 1e7] including both endpoints, equal weights.

## 3. Observed and predicted quantities
Observed: O(x) = |S'(10x) - S'(x)|^2 * log(x) / pi(x, 10x], where pi(x, 10x] = number of primes p > 7 in (x, 10x].
   Observed value: mean of O(x_k) over the grid (call it O-bar).
Prediction (primary): M_H = mean over the same grid of |D_H(x)|^2 * log(x) / den(x), with
   D_H(x) = - sum over |gamma| <= H of [li((10x)^rho) - li(x^rho)],
   den(x) = li(10x) - li(x).
   li(z^rho) is evaluated by the asymptotic series e^w/w * sum over k of k!/w^k with w = rho log z, truncated at the smallest term.
   This is an exact finite-grid average. It includes the finite-window cross terms.
Decomposition, reported separately:
   diagonal D_H = mean over the grid of sum over |gamma| <= H of |li-difference|^2 * log(x)/den(x);
   cross C_H = M_H - D_H;
   tail T_H (diagonal only): mean over the grid of (10x/log^2(10x) + x/log^2(x)) * 2 * tail_sum(d, H) * log(x)/den(x),
   with tail_sum(d, H) = integral from H to infinity of (1/2 pi) log(d g / 2 pi) / (1/4 + g^2) dg.
   The tail T_H is NOT added to M_H in the primary comparison. Cross terms beyond H are not controlled; this is covered by the convergence rule.

## 4. Normalisation
Primary: observed uses exact pi(x, 10x]. Prediction uses li(10x) - li(x) (prime number theorem, not tuned).
   Difference between the two counts over [1e6, 1e7]: about 0.04 per cent (586,081 exact vs about 586,292 from li). Negligible.
Secondary, reported for transparency: prediction with x/log x in place of li, which is about 7 per cent lower at x = 1e6.
   NOTE: in Stage 2 the x/log x normalisation agreed better with the data than li did (the li-based version gave 0.87-0.94 against 0.90-1.03 observed).
   That tension is not resolved. We report both, and the primary is the li version fixed in advance.

## 5. Primary criteria (frozen if approved)
S1 (scale): ratio_60 = O-bar / M_60, for each of the 20 characters. Pass if 0.85 <= ratio_60 <= 1.15. Report all 20 values, median, mean, min, max.
S2 (convergence): for subset {2, 8, 12, 16, 20}, |ratio_100 - ratio_60| < 0.05.
S3 (ordering): for the 10 Stage 1 pairs (1,2), (3,4), ..., (19,20), the sign of M_60(max) - M_60(min) matches the sign of O-bar(max) - O-bar(min) in at least 8 of 10 pairs.
Descriptive: correlation of log(ratio_60) with log(conductor); residual by character type.
Interpretation grid: S1 and S3 pass, S2 pass: supports the averaged mechanism for the Stage 1 interval.
   S1 pass, S3 fail: scale only. S1 fail, S3 pass: relative behaviour only. Both fail: model insufficient.

## 6. Pre-freeze diagnostics (prediction side only; no observed values used)
Computed on the same grid with zeros to height 100 for all 20 characters:
   cross-term size |C_60| / D_60 ranges from 0.01 to 0.18 (median about 0.06).
   Change in M from H = 60 to H = 100: about 1 to 3 per cent per character.
   Diagonal tail estimate T_60: about 1 to 2 per cent of M_60.
These show the averaged prediction is stable in height, with cross terms small but not negligible. They are a check on the design, and they
do not change the primary criteria.

## 7. Limitations (to be stated in any write-up)
- The 20 characters were selected by their Stage 1 contributions. They are a diagnostic sample, not a random sample of the 143.
- H1 is an assumption.
- The asymptotic li series has error of order the smallest term, about e^{-|w|}, with |w| >= 0.5 log(1e5) about 5.8.
- The primary test is a mean over one family of intervals (starting points between 1e5 and 1e7). It does not establish a prediction for each individual interval.
- Stage 2 used a similar window and gave a window-average result; Stage 4b tests the interval statistic, so the two should not be merged.

## 8. Process
No criteria, tolerances, subsets or characters will be changed after the observed values are computed. Any deviation will be reported as a
deviation, not as a pass.
