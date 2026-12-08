# Frozen protocol: 20-character study, modulus 630 (written before computing any new zeros)

Characters: the 20 frozen characters in FROZEN_SELECTION_630.md, identified by (j,k,l).
Primitive characters: chi* of conductor d = d3*d5*d7 with j' = j if d3 > 1 else 0, k' = k if d5 > 1 else 0,
  l' = l if d7 > 1 else 0; chi*(n) = 0 if gcd(n,d) > 1.
Zeros: all zeros of L(s, chi*) and of its conjugate, with ordinates up to H = 100, both signs; zeros with 0 < gamma <= 60 for the
  primary cutoff H = 60. Multiplicities counted; the zero-count check against the Riemann-von Mangoldt estimate is reported.
Subset for H = 100 convergence: characters 2, 8, 12, 16, 20 of the frozen list.

Observed quantity (primary): mean over 600 log-spaced x in [1e5, 1e8] of A'(x) log x, where
  A'(x) = |S'(x)|^2 / pi(x), S'(x) = S(x) + (1/2) sum_{p <= sqrt x} chi(p)^2 + (1/3) sum_{p <= x^(1/3)} chi(p)^3,
  pi(x) counts primes <= x not dividing 630, S(x) = sum over those primes of chi(p).
  The uncorrected observed value (S instead of S') is reported as well. The explicit formula models S', so S' is primary.
Predicted quantity: M_H = mean over the same log-range of |sum over zeros rho with |gamma| <= H of e^{i gamma t}/rho|^2,
  t = log x, computed exactly as a double sum; plus the diagonal P_diag = sum over |gamma| <= H of 1/|rho|^2.
Primary statistic: ratio observed / M_H, acceptance interval [0.85, 1.15], applied to each of the 20 characters at H = 60.
Tail beyond H is reported separately, as the density-based estimate of the diagonal tail, with its uncertainty.
Convergence: for the subset, |ratio(H=100) - ratio(H=60)| < 0.05.
Ordering (within-conductor test): for each of the 10 conductor pairs (min, max), predicted order agrees with observed order
  in at least 8 of 10 pairs.
Exclusions: none. Missing or failing zeros are reported explicitly.
Method note: zeros for complex characters are located by minima of |F| on the critical line, refined by Newton's method
  on the complex function, rather than by sign changes of a real projection with a fixed phase.
written 2026-12-07T18:28:15Z
