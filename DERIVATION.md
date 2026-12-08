# Derivation of the zero-sum prediction for mean contributions (primitive chi, complex or real)

1. Prime-power identity. For n = p^k, Lambda(n)/log n = 1/k. Hence
   sum_{n<=x} Lambda(n) chi(n)/log n = S(x) + (1/2) sum_{p<=x^(1/2)} chi(p)^2 + (1/3) sum_{p<=x^(1/3)} chi(p)^3 + O(x^(1/4)),
   where S(x) = sum_{p<=x} chi(p). Call the left side and the corrections together S'(x).
2. Explicit formula. psi(x,chi) = -sum over nontrivial zeros rho of x^rho/rho + O(log x), summed over all zeros
   with multiplicity, both signs of imaginary part. Partial summation gives
   sum_{n<=x} Lambda(n) chi(n)/log n = -sum_rho li(x^rho) + O(1).
   So S'(x) = -sum_rho li(x^rho) + O(1), and li(x^rho) = x^rho/(rho log x) (1 + O(1/log x)).
3. Mean value. Put t = log x. Then x^{i gamma} = e^{i gamma t}, and |x^rho| = sqrt(x) because Re rho = 1/2.
   For finitely many distinct frequencies, the mean of |sum_j c_j e^{i gamma_j t}|^2 over t tends to sum_j |c_j|^2
   (Parseval for almost periodic functions). Here c_rho = 1/(rho log x) up to a factor, so
   mean_t |S'|^2 -> (x / log^2 x) * sum_rho 1/|rho|^2.
4. Normalise by pi(x) ~ x/log x: mean_t of A'(x) log x -> sum_rho 1/|rho|^2 =: Sigma.
5. Which zeros. All zeros of L(s,chi) for the primitive character chi* of the conductor, with multiplicity. For real chi,
   Sigma = 2 * sum over gamma>0. For complex chi, Sigma = sum over gamma>0 of chi plus sum over gamma>0 of conj(chi).
   Zeros with Re s = 0 from Euler factors at p dividing 30 but not the conductor contribute O(1) and are negligible.
6. Error sources: O(1/log x) from li versus x/log x; finite-range error of order 1/(L * gap), where L is the length
   of the log-range; truncation of the zero sum at height H, approximated by the density tail (1/2pi) log(d gamma/2pi).
7. Why the median test was wrong: step 3 is a statement about the mean. It does not imply that |S'|^2 is exponentially
   distributed, so the median ratio ln 2 was not a theorem-based criterion.
