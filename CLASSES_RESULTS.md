# Residue-class uniformity: results (see PREDICTION_CLASSES.md)

## Exact identity (Parseval over characters)
For primes not dividing q, with pi(x,chi) = sum over p <= x of chi(p) and M = pi(x)/phi(q):
  chi2_q(x) = (1/pi(x)) * sum over nonprincipal chi of |pi(x,chi)|^2.
Random model: E|pi(x,chi)|^2 = pi(x), so chi2 = phi - 1.
Zero-driven model: |pi(x,chi)|^2 ~ C(q) x / log^2 x, so chi2 ~ (phi-1) C(q) / log x.
Define C(q,x) = chi2 * log x / (phi - 1). Under the zero-driven model C is constant in x.

## Results (x = 1e5 and 1e7 unless stated)
modulus | phi | chi2(1e5) | chi2(1e7) | ratio 1e5/1e7 | C(q) at 1e5 | C(q) at 1e7 | C(q) at 1e6
   30   |  8  |   0.26    |   0.25    |    1.04       |    0.43     |    0.42     |   0.32
  210   | 48  |   5.79    |   4.56    |    1.27       |    1.42     |    1.29     |   1.44
  630   | 144 |  27.17    |  18.69    |    1.45       |    2.19     |    2.11     |   2.26
 2310   | 480 | 145.13    |  99.06    |    1.47       |    3.49     |    3.33     |   3.20

Predicted ratio 1e5/1e7 under chi2 ~ 1/log x: log(1e7)/log(1e5) = 1.40.
Under the random model (chi2 constant): 1.00.
Observed ratio for 630 (1.45) and 2310 (1.47) sits near 1.40 and well away from 1.00.
Significance (approximate): under the flat model the ratio has expected value 1.00 and standard deviation sqrt(2) times the relative sd of one chi2. For 2310 (df 479, relative sd 6.5%) the ratio sd is about 0.09, so 1.47 is about 5 sigma from 1.00. For 630 (df 143, relative sd 11.8%) the ratio sd is about 0.17, so 1.45 is about 2.7 sigma from 1.00. These treat chi2 as a scaled chi-square, which is only approximate here.

## Pre-registered outcomes
P-A1 (modulus 630, max/min of T = chi2 log x / phi at five x values <= 1.5): observed 1.19. PASS.
     The threshold did not separate the models: the random model gives a T ratio of about 1.40 in
     expectation, under the 1.5 threshold. The chi2-ratio test above is the sharper check.
P-B1 (T for q in {30, 210, 630, 2310} at x = 1e6 within a factor 1.5): observed factor 11.4. FAIL.
     C(q) rises with the modulus: about 0.3, 1.4, 2.3, 3.2 at x = 1e6. The prediction assumed C
     was modulus-independent; it is not, and the dependence is not explained yet.

## Reading
- Class counts are far more uniform than independent random selection at every modulus tested.
  chi2/(phi-1) is about 0.03, 0.1, 0.2 and 0.2 for 30, 210, 630, 2310 at x = 1e6.
- At fixed modulus the deficit shrinks like 1/log x, which fits the zero-driven heuristic; flat
  behaviour is excluded for 630 and 2310.
- C(q) depends on the modulus. A natural guess is growth with log q (the zero density grows with log q),
  but I have not derived or tested that, and the four points here are not enough to fit it.
- The statement "the Dirichlet L-functions explain the 27.17" is now a precise, testable claim:
  C(630) should match an explicit-formula prediction built from the zeros of the 144 characters mod 630.
  We have zeros for only seven characters (mod 30), so this is not yet checkable.
