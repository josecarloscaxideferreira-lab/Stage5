# Odd-term check: grid rms versus value at x = 1e8 (sigma = 0.1)

Term added to E_spec for each spoke a: (1/8) * sum over odd characters of Re(conj(chi(a)) - 1) * (-w-hat(-1)/x),
with w-hat(-1) = 0.179973, odd characters chi3, chi3_chi5_sq, chi5, chi5_conjugate, x on a 500-point log grid in [1e5, 1e8].

spoke | total weight | |term| at x = 1e8 | grid rms of term | observed rms without term | observed rms with term
  7   |   -0.5       |  9.0e-10           |  2.435e-07       |  2.499e-07                 |  5.585e-08
 11   |   -0.5       |  9.0e-10           |  2.435e-07       |  2.457e-07                 |  3.244e-08
 13   |   -0.5       |  9.0e-10           |  2.435e-07       |  2.463e-07                 |  3.685e-08
 17   |   -0.5       |  9.0e-10           |  2.435e-07       |  2.464e-07                 |  3.738e-08
 19   |   -0.5       |  9.0e-10           |  2.435e-07       |  2.472e-07                 |  4.247e-08
 23   |   -0.5       |  9.0e-10           |  2.435e-07       |  2.478e-07                 |  4.585e-08
 29   |   -1.0       |  1.8e-09           |  4.871e-07       |  4.874e-07                 |  1.721e-08

The grid rms of the term matches the residual before it is added. The value at x = 1e8 is about 270 times smaller,
because the rms is dominated by x near 1e5, where 1/x is largest.
