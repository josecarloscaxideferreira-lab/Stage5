# Pre-registered predictions (written before any computation)

Sieve to 1e8. Checkpoints x = 10^3, 10^4, ..., 10^8.

P1 (prime count vs li). li(x) - pi(x) > 0 at every checkpoint. The relative
    error |li(x)-pi(x)|/pi(x) is below 0.2% at x = 10^8.
    Baseline: x/log x (no correction) is off by about 5-8% at 10^8.

P2 (twin primes, Hardy-Littlewood). pi2(x) / (2*C2*li2(x)) is within 2% of 1
    at x = 10^6, 10^7, 10^8, where C2 = 0.6601618158... and
    li2(x) = int_2^x dt / log^2 t.
    Baseline: pi2(x) / (x/log^2 x) is about 1.5 at 10^8, not 1.

P3 (prime race mod 4). The first lead change of pi(x;4,3) - pi(x;4,1) is at
    x = 26861 (recalled from the literature, not checked here). Up to 1e8 the
    number of lead changes is at least 1, and pi(x;4,3) leads at more than
    90% of checkpoints x = 10^k * j.

Anything that disagrees with these is reported as a disagreement, not explained away.
written 2026-12-06T08:45:46Z
