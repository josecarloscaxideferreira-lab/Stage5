# High-x residual at sigma = 0.1 (height 110, refined zeros, odd term): hypotheses tested

Residual at x ~ 1e8: rms about 1.2e-7 on spoke 7, 3e-8 to 1e-7 on the other spokes. Relative about 1e-10.

## Ruled out or bounded
- Phase argument reduction in exp((1/2 + i gamma) log x): mpmath phase vs float64 phase differ by
  8.3e-11 absolute at x = 1e8 (1.1e-12 at x = 1e5). PASS of P-P1 (threshold 1e-9). Not the source.
  The document's estimate of 1e-8 to 1e-7 omitted |w-hat(gamma)| and the coefficients; corrected estimate ~1e-10.
- Mellin quadrature (float64 Gauss-Legendre, 6000 nodes) vs mpmath: 6e-14 at gamma = 2.7, better elsewhere.
  PASS of P-P2. Not the source.
- Truncation: heights 110 and 120 agree (before odd term). Not the source.
- Zero ordinates: low zeros match 30-digit recomputation to float64 resolution; zeros above 106 to 3e-14.
  Not the source.
- Sequential vs pairwise summation: pairwise reduces the top-100 rms by only 1.06 to 1.42x. FAIL of P-S1
  (predicted 3x). Summation explains at most about 30% of the high-x residual.

## Not explained
About 70% or more of the high-x residual (about 1e-7 absolute, about 1e-10 relative) has no identified source.
The residual grows roughly linearly with x (spoke 7: 2e-9 at x ~ 1e5.7, 1.2e-7 at x ~ 1e7.5).

## Consequence for the paper
Quote sigma = 0.1 relative RMS as 2e-11 to 6e-11 (height 110, odd term included), and say the
high-x residual of about 1e-10 relative is not yet attributed. Do not attribute it to float64
phase precision or to summation (both ruled out or bounded).
