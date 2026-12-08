# DRAFT, NOT YET APPROVED, NOT YET RUN: Stage 4b (ensemble-averaged interval statistic)

Motivation: Stage 4 tested a single interval, where the explicit formula is not controlled by zeros up to height 100.
Stage 2 succeeded for window averages. Stage 4b uses the same interval length but averages over the starting point.

Observed: O(x) = |S'(10x) - S'(x)|^2 / pi(x, 10x] * log x, averaged over 600 log-spaced x in [1e5, 1e7].
Prediction (derived; see below): P(L) = sum over all zeros rho with |gamma| <= H of
  (e^L + 1 - 2 e^{L/2} cos(gamma L)) / ((e^L - 1) |rho|^2), with L = log 10.
  Diagonal only; no cross terms survive the average, and the sum converges, so the tail beyond H is small and reported separately.
Primary statistic: mean(O) / P(L) at H = 60, tolerance [0.85, 1.15], applied to each of the 20 characters.
Normalisation: leading order (pi(10x) - pi(x) approximated by 9x / log x; li(x^rho) approximated by x^rho / (rho log x)).
  Corrections are of order 5 to 8 per cent. Their sign is recorded in advance: exact pi(x) lowers the prediction by about 8 per cent.
Convergence: H = 100 on the subset 2, 8, 12, 16, 20; |ratio100 - ratio60| < 0.05.
Ordering: frozen Stage 1 pairs, predicted order of P(L) against observed order of the mean of O, at least 8 of 10.

Derivation: S'(y) - S'(x) = -sum_rho x^rho (e^{rho L} - 1)/(rho log x) + O(1) for y = e^L x. Averaging |.|^2 over t = log x,
  cross terms between distinct gamma average to zero, giving mean_t |.|^2 = (x / log^2 x) sum_rho |e^{rho L} - 1|^2 / |rho|^2.
  Dividing by pi(x,y] = (e^L - 1) x / log x and multiplying by log x gives P(L).
Status: this is a new protocol. It requires explicit approval before it is run.
