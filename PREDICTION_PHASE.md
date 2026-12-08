# Pre-registered before running (phase argument-reduction test)

Test: at sigma = 0.1, zeros <= 110 (mixed refined/stored list), odd term on, recompute the
spectral side Psi_chi(x) = sum_gamma x^{1/2+i gamma} w-hat(1/2+i gamma) with the phase
exp((1/2+i gamma) log x) evaluated in mpmath at 30 digits, keeping the float64 w-hat.
Compare the resulting spectral E_a with the float64 E_a at x = 1e5 and x = 1e8.

Corrected estimate (the document's per-term estimate omitted |w-hat(gamma)| and the 1/2 coefficient):
  phase error per zero ~ gamma log x * 1.1e-16 ~ 4e-14 rad for gamma ~ 20 at x = 1e8,
  |w-hat(20)| ~ 0.065, coefficient ~ 2, amplitude x^{1/2} = 1e4,
  per-term error ~ 2 * 0.065 * 1e4 * 4e-14 ~ 5e-11; summed over zeros, a few times 1e-10 at most.

P-P1: |E_float - E_mp| <= 1e-9 absolute on every spoke at x = 1e8 (phase precision is not
      the source of the 1e-7 residual at high x). If the difference is about 1e-7, the document's
      hypothesis is confirmed and my estimate is wrong.
P-P2: the mp and float64 w-hat values agree to 1e-12 at sampled gamma (Mellin quadrature is not
      the source).
written 2026-12-06T12:26:13Z

Result: P-P1 PASS. |E_float - E_mp-phase| = 1.1e-12 at x = 1e5 and 8.3e-11 at x = 1e8.
        Phase argument reduction contributes about 1e-10 absolute, not the 1e-7 residual.
        P-P2 PASS. Mellin quadrature agrees with mpmath to 6e-14 at gamma = 2.7 (relative 4e-13) and better elsewhere.

P-S1 (sequential summation at high x, sigma = 0.1, height 110, odd term): replacing the bincount
     sum in E_arith by pairwise masked sums (np.sum) reduces the rms residual over the top 100
     grid points by at least 3x on every spoke. Basis: earlier bincount-vs-pairwise difference
     about 1.4e-8 at x = 1e8; the observed high-x residual is about 1.2e-7 on spoke 7.
written 2026-12-06T12:28:17Z
