# Pre-registered before running (finite-window averaging and conventions, mod 30)

Exact finite-window prediction. Let t = log x, window [t1, t2] = [log 1e5, log 1e8], L = t2 - t1.
  M_chi = (1/L) * integral over the window of |sum over ALL zeros rho of e^{i gamma t}/rho|^2 dt
        = sum over pairs rho, rho' of (1/rho) * conj(1/rho') * I(gamma - gamma'),
  I(D) = (1/L) integral_{t1}^{t2} e^{i D t} dt  (equals 1 when D = 0).
  R_pred = M_chi / Sigma_chi, with Sigma_chi = sum over all zeros of 1/|rho|^2 (tail beyond height 180 in Sigma only).
Zeros: all zeros of L(s,chi), gamma taken from both signs (negative ordinates of chi are conjugates of positive ordinates of conj(chi)).

P-W1: for each of the seven characters, |R_empirical - R_pred| < 0.03, where R_empirical is the earlier empirical mean ratio
      on the same window.
P-W2 (factor-of-two convention): using positive ordinates of chi alone in the denominator instead of both signs roughly doubles
      the real-character ratios (predicted factor about 2), so the two-sided sum is the one that matches.
Caveat: O(1/log x) corrections from li versus x/log x are not included; they are of order 2-5% for the lowest zeros.
written 2026-12-06T22:09:05Z

RESULT of P-W1 (finite-window cross terms with 1/rho approximation): FAIL. Three characters differ by 0.034, 0.035, 0.060.
P-W2 (factor of two): PASS. Two-sided sum equals 2 x positive-only for real characters.

P-W3 (corrected normalisation): replace 1/rho by li(x^rho), using the asymptotic series
  li(z) ~ (z/log z) * sum_{k=0..4} k!/(log z)^k, with the actual pi(x) and log x on the same 600-point grid as the empirical run.
  Prediction: |R_pred3 - R_emp| < 0.02 for all seven characters.
Note: a pointwise explicit-formula check with 180 zeros is not meaningful, because the truncation error of the zero sum
at x near 1e6 is larger than the signal. The mean-square statement is the one that can be tested.
