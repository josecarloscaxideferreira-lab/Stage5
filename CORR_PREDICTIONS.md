# Correlation test: pre-registered predictions (as stated in the reviewer document)

C1. At sigma=0.1, over 500 log-spaced x in [1e5, 1e8], Pearson rho_a between
    E_a^arith(x_i) and E_a^spec(x_i) is > 0.9 for every spoke a in {7,11,13,17,19,23,29}.
C2. RMS(E_a^arith - E_a^spec) / std(E_a^arith) < 0.1 for every spoke.

Implementation note recorded before running: the arithmetic side must include
prime powers p^k (k >= 2) and the spectral side must include the imprimitive
correction, both as in the verified recon2.py. Thresholds are not changed.
written 2026-12-06T08:51:49Z
