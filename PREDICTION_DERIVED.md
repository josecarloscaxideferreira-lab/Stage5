# Pre-registered before running (derived prediction, mod 30, longer x-range)

Derivation (see DERIVATION.md): with S'(x) = S(x) + (1/2) sum_{p<=sqrt x} chi(p)^2 + (1/3) sum_{p<=x^(1/3)} chi(p)^3,
  S'(x) = -sum over all zeros rho of L(s,chi) of li(x^rho) + O(1),
  and with t = log x, the mean over t of |S'|^2 tends to (x/log^2 x) * Sigma, Sigma = sum over all zeros of 1/|rho|^2.
Test statistic: R_chi = mean over log-uniform x in [1e5, 1e8] of A'_chi(x) log x / Sigma_chi,
  A'_chi(x) = |S'_chi(x)|^2 / pi(x), pi(x) counting primes not dividing 30.
P-D1: R_chi in [0.9, 1.1] for all seven characters mod 30.
Basis: the mean-value theorem for finitely many distinct frequencies gives the limit with no random-phase assumption;
finite-range error is of order 1/(L * gap between zeros), so a longer range should bring R closer to 1.
The previous range [1e5, 1e7] gave 0.95 to 1.08.
written 2026-12-06T22:06:00Z
