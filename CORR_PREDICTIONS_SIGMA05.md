# C3-C5 pre-registered predictions (as stated in the reviewer document)

C3. sigma=0.05, zeros to height 150, 500 log-spaced x in [1e5,1e8]:
    relRMS < 0.1 and rho > 0.9 on every spoke.
C4. relRMS at sigma=0.05 is within a factor 2 of the sigma=0.1 value.
C5. With the imprimitive term omitted at sigma=0.05, relRMS >= 1e-3.

Notes recorded before running:
 (a) An earlier sigma=0.05 run (zeros to 150, full assembly, four points x<=1e7)
     already gave residual <= 1e-4 up to 1e6 and about 5e-4 at 1e7. C3 is therefore
     not blind; the 500-point run is new data but the same implementation.
 (b) C5's reasoning is wrong. The imprimitive term carries a Gaussian weight
     exp(-((p^k/x-1)/sigma)^2), so a narrower sigma suppresses it more, not less.
     Its RMS should fall roughly like sqrt(sigma). C5 is kept as written and will
     be evaluated as written.
 (c) The factor-2 criterion in C4 compares two numbers near 1e-7, which may be
     dominated by quadrature and rounding effects rather than the zeros.
written 2026-12-06T08:57:44Z
