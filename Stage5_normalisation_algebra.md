# Why the li-versus-count denominator changes the ratios so little (post hoc, modulus 1155)

Notation: N(x) = |S'(10x)-S'(x)|^2 log x (observed numerator), Q(x) = (|sum of Delta_rho(x)|^2 + 2(A(x) I0 - B(x) I1)) log x (prediction numerator, H = 150),
den(x) = li(10x) - li(x), cnt(x) = pi(10x) - pi(x) over the eligible primes, eps(x) = den(x)/cnt(x) - 1.

Ratio with the li denominator: R_li = mean(N/den) / mean(Q/den).
Ratio with the count denominator: R_cnt = mean(N/cnt) / mean(Q/cnt).
Since 1/cnt = (1+eps)/den, R_cnt/R_li = (1 + E_wN[eps]) / (1 + E_wQ[eps]), where wN = (N/den)/sum(N/den), wQ = (Q/den)/sum(Q/den).
To first order: R_cnt/R_li - 1 = E_wN[eps] - E_wQ[eps].

Numerical check (all 20 characters): the actual change agrees with this first-order expression to about 0.1% of the change; the changes are of order 1e-6 or smaller.
max |eps| over the grid is 1.39e-3, so each individual term is at most about 1e-3, but the two weighted averages nearly coincide.

Interpretation: the ratio is insensitive to a smooth multiplicative normalisation error to the extent that the observed and predicted weights N/den and Q/den have the same shape along x.
That is a consequence of the agreement itself, so it is not independent evidence for the normalisation. It would fail if eps varied strongly over the grid in a way correlated with N/Q.

Consistency checks run alongside: mean(Q/den) reproduces the frozen P150 and mean(N/cnt) reproduces the frozen O-bar, both to machine precision.
