# Pre-registered before running (Stage 2 pilot: zero-sum mechanism, seven characters mod 30)

Prime sums are corrected to isolate the zero contribution:
  S'(x) = S(x) + (1/2) sum over p <= x^(1/2), p not dividing 30, of chi(p)^2 + (1/3) sum over p <= x^(1/3) of chi(p)^3,
  from pi(x,chi) = sum over zeros li(x^rho) - (1/2) pi(x^(1/2), chi^2) - (1/3) pi(x^(1/3), chi^3) + small terms.
Zero-driven prediction for the normalised contribution (diagonal terms, averaged over log x):
  A'_pred(x) = (x / log^2 x) * Sigma / pi_q(x),  Sigma = sum over ALL zeros rho of L(s,chi) of 1/|rho|^2,
  where for a real character Sigma = 2 * sum over positive ordinates, and for a complex character the sum over
  positive ordinates of chi and of its conjugate. Tail beyond height 180 uses the density (1/2pi) log(d gamma / 2pi).
Test: the median over x in [1e5, 1e7] of A'(x)/A'_pred(x) lies in [0.8, 1.25] for every one of the seven characters.
Caveat recorded in advance: cross terms between zeros close in height do not average out over a range of only
log(100) units, so deviations are expected, especially for characters with close low zeros.
written 2026-12-06T21:52:58Z
