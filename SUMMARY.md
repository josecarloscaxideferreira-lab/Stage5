# Post hoc diagnostics (modulus 1155). NOT part of the frozen verdict. Labelled and kept separate.

## Denominator consistency (diagnostics/denominator_sensitivity.py)
- li(10x) - li(x) versus the actual prime count pi(10x) - pi(x): maximum relative difference over the 600-point grid 1.39e-3 (median 2.39e-4).
- Ratios with consistent normalisations (prediction and observed both li, or both count):
  li-consistent: S1 PASS (0.98759 to 1.01333), S2 PASS, S3 8 of 10.
  count-consistent: S1 PASS (0.98759 to 1.01333), S2 PASS, S3 8 of 10.
- Ratio change between the two normalisations: at most about 4e-7 on R-min and R-max.
- Conclusion: the normalisation mismatch in the frozen code is real in form but negligible numerically at this range.

## Full prime-power sum J (diagnostics/full_J_sensitivity.py)
- Observed statistic with J (all k), frozen predictions and count denominator:
  S1 PASS (0.9865 to 1.0153); S2 PASS (previously not computed); S3 9 of 10 (the change is a degenerate conjugate pair flipping on floating-point noise).
- The frozen result remains S3 8 of 10 with the k <= 3 statistic.
