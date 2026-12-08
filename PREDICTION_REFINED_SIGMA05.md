# Pre-registered before running (this session)
Test: sigma = 0.05, height 180, zeros <= 106 replaced by zeros_full_refined.json (30-digit refined,
zeros > 106 unchanged, which were verified accurate to 3e-14 at 35 sampled heights).
P-R1: rms residual drops by at least 3x on every spoke relative to the unrefined h=180 run
      (rms 3.2e-5 to 5.9e-5).
P-R2: relRMS falls below 1e-8 on every spoke.
Reason: the stored zeros <= 106 are off by up to 4.6e-9, and |w(gamma)| is about 27x larger
at sigma = 0.05 than at sigma = 0.1 for gamma ~ 50, so the zero error should matter more here.
A "no change" result would contradict this and would point to a bug in the other run.
written 2026-12-06T12:06:55Z
