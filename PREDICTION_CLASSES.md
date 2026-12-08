# Pre-registered before running (residue-class uniformity vs x and modulus)

Statistic: chi2_q(x) = sum over units a mod q of (N_a - M)^2 / M, with M = (primes not dividing q up to x)/phi(q).
Normalised: T_q(x) = chi2_q(x) * log(x) / phi(q).

Two models:
  random (independent primes with equal class probability): chi2 ~ phi - 1, so T ~ log x (grows with x).
  zero-driven (class deviations from the L-function zeros, variance ~ 1/log x relative to Poisson):
     chi2 ~ kappa * phi / log x, so T ~ kappa, constant in x.

P-A1 (modulus 630): max/min of T_630(x) over x in {1e5, 3e5, 1e6, 3e6, 1e7} is at most 1.5.
     The random model predicts a ratio of about log(1e7)/log(1e5) = 1.4 in expectation, so this
     threshold is only a weak separator; the test is mainly whether T grows like log x.
P-B1 (modulus comparison at x = 1e6): T_q for q in {30, 210, 630, 2310} lies within a factor 1.5 of
     each other, if the zero-driven model is modulus-independent in kappa.
Caveat recorded in advance: for q = 2310 the expected count per class is small below x = 1e6, so
     chi2 approximations are less reliable there.
written 2026-12-06T21:29:50Z
