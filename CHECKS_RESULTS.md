# Checks before the 20-character study (mod 30 pilot; see PREDICTION_WINDOW.md)

Factor of two (P-W2): PASS. For real characters the two-sided zero sum is exactly 2 x the positive-only sum.
  The empirical ratios near 1 therefore match the two-sided convention.

Finite-window cross terms (P-W1): FAIL at 0.03 tolerance, but the exact cross-term prediction explains most of the spread.
  Predicted 0.93 to 1.01 against empirical 0.90 to 1.03. Largest residual 0.060 (chi3 chi5^2).

Normalisation with li(x^rho) and the exact pi(x) (P-W3): FAIL. The O(1/log x) corrections move the predictions the wrong way.
  Predicted 0.87 to 0.94, so the corrected prediction is worse for chi3 and chi5^2 and better only for chi3 chi5^2.
  The -8% from exact pi(x) against x/log x is the main effect, so the leading 1/rho normalisation is the better approximation here.

Table (ratios, emp = observed mean ratio):
  character            emp    1/rho window    li + exact pi
  chi3                 1.000  0.966 (0.034)   0.892 (0.108)
  chi5^2 (real)        1.028  0.993 (0.035)   0.920 (0.108)
  chi3 chi5^2          0.899  0.959 (0.060)   0.892 (0.007)
  chi5, conj           0.922  0.932 (0.010)   0.866 (0.056)
  chi3 chi5, conj      0.985  1.011 (0.026)   0.940 (0.045)

Not resolved: the residual offset of 0.01 to 0.06 after the finite-window correction. Candidate sources are
  the truncation of the zero sum at height 180, and terms in the explicit formula beyond those included.
Pointwise explicit-formula checks are not meaningful at height 180, because the zero-sum truncation error at x near 1e6
  exceeds the signal. Only the mean-square statement can be tested.
