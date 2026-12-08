# Stage 4b FROZEN protocol (v3). Written before any Stage 4b observed value is computed.

## 1. Hypotheses (stated, not verified)
H1 (RH for the relevant L-functions up to height 100): all nontrivial zeros of L(s, chi*) and of its conjugate with |gamma| <= 100 lie on Re s = 1/2.
   Assumed. The zero finder searches only the critical line and cannot detect off-line zeros.
H2 (explicit formula, leading order): S'(y) - S'(x) = - sum over all nontrivial zeros rho of Delta_rho(x) + O(1), with
   Delta_rho(x) = integral from log x to log(10x) of e^{rho u}/u du = li((10x)^rho) - li(x^rho).
H3 (tail model): the zero density (1/2pi) log(d g / 2pi) describes zeros above the computed height. This is a heuristic
   model. It is NOT a consequence of H1 up to height 100, and it is reported separately from the primary prediction.

## 2. Definitions
Characters: the frozen 20 (ids 1-20 of FROZEN_SELECTION_630.md). Conjugates are paired zero sets, not independent observations.
Corrected prime sum: S'(x) = S(x) + (1/2) sum_{p<=sqrt x, p>7} chi(p)^2 + (1/3) sum_{p<=x^(1/3), p>7} chi(p)^3, with S(x) = sum_{7<p<=x} chi(p).
Zero convention: zeros of chi* with positive ordinate, plus conjugates of the positive ordinates of conj(chi*) taken with negative
   ordinate; multiplicities counted; both signs included.
Grid: 600 points x_k, log-spaced over [1e5, 1e7], endpoints included, equal weights.

## 3. Observed statistic
O(x) = |S'(10x) - S'(x)|^2 * log(x) / pi(x, 10x], pi(x,10x] = number of primes p > 7 in (x, 10x].
Observed value: O-bar = mean of O(x_k) over the grid.

## 4. Primary prediction (leading normalisation as frozen; the denominator is the PNT interval count)
M_H = mean over the grid of |D_H(x)|^2 * log(x) / den(x),
  D_H(x) = sum over zeros with |gamma| <= H of Delta_rho(x),
  den(x) = li(10x) - li(x).
Delta_rho(x) is evaluated as the difference of the asymptotic series e^w/w * sum_k k!/w^k at w = rho log(10x) and w = rho log x,
  truncated at the smallest term. Verified: this difference agrees with numerical integration of the exact integral to
  about 5e-11 relative for x in {1e5, 1e6, 1e7} and gamma in {2.7, 14.1, 40.3, 60, 100}. Individual li values are not used.
Decomposition, reported separately:
  diagonal D_H = mean over the grid of sum over |gamma| <= H of |Delta_rho|^2 * log(x)/den(x);
  cross C_H = M_H - D_H (finite-grid cross terms, included in M_H).

## 5. Tail (reported separately, not added to M_H)
Diagonal tail beyond H, leading order with the endpoint-interference term (verified against exact values to 1e-3 relative at
  gamma = 14.1 and 1e-5 at gamma = 60, x = 1e6):
  |Delta_rho(x)|^2 ~ [A(x) - B(x) cos(gamma L)] / |rho|^2, with
  A(x) = 10x/log^2(10x) + x/log^2(x),  B(x) = 2 sqrt(10) x /(log(10x) log(x)),  L = log 10.
  T_H(x) = 2 * integral from H to infinity of dens(g) * [A(x) - B(x) cos(g L)] / (1/4 + g^2) dg * log(x)/den(x),
  dens(g) = (1/2pi) log(d g / 2pi). The factor 2 is for both signs. Averaged over the grid: T_H.
  Status: heuristic under H3. Reported, not included in M_H or in any pass criterion.

## 6. Secondary normalisation (reported, not a pass criterion)
den_alt(x) = 10x/log(10x) - x/log(x). Secondary prediction M_H^alt uses den_alt. Reported alongside M_H.

## 7. Pass criteria (frozen)
S1 (scale): ratio_60 = O-bar / M_60 for each of the 20. Pass if 0.85 <= ratio_60 <= 1.15. Report all 20, median, mean, min, max.
S2 (convergence, subset 2, 8, 12, 16, 20): |O-bar/M_100 - O-bar/M_60| < 0.05.
S3 (ordering): for the 10 frozen pairs (1,2), (3,4), ..., (19,20) (Stage 1 min/max labels), sign of M_60(max) - M_60(min) equals sign of
   O-bar(max) - O-bar(min) in at least 8 of 10 pairs.
Descriptive: correlation of log(ratio_60) with log(conductor); the secondary normalisation ratios; diagonal, cross and tail values.
Interpretation grid: S1 pass and S3 pass supports the averaged mechanism for this interval family and this sample.
   S1 pass, S3 fail: scale only. S1 fail, S3 pass: relative behaviour only. Both fail: model insufficient for this statistic.
Tolerances, subsets and pairs are fixed. No exclusions. Any deviation will be reported as a deviation.

## 8. Limitations (to accompany any report)
- The 20 characters were selected by Stage 1 contributions; they are a diagnostic sample, not a random sample of 143.
- H1 is assumed. H3 is a heuristic. The tail is not part of any pass criterion.
- The test concerns a family of intervals, averaged over starting points. It does not predict individual intervals.
- The li-versus-x/log x normalisation tension from Stage 2 is unresolved; both are reported.
- Stage 2's agreement is a window-average result, a different statistic from this one.
frozen at 2026-12-07T23:59:14Z
