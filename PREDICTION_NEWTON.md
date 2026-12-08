# Pre-registered (before running)
Refining all zeros <= 100 by Newton's method on L(1/2+it,chi) (Hurwitz-zeta evaluation)
shifts stored ordinates by up to about 5e-9 (measured on 4 zeros).
P-N1: at sigma = 0.1 with the refined lists, the rms residual drops by at least 3x on every spoke
      relative to the stored-zero run (rms 3.7e-5 to 7.3e-5).
P-N2: if P-N1 fails, zero ordinate error is not the main contributor to the sigma = 0.1 residual floor.
written 2026-12-06T09:39:22Z

# Pre-registered for sigma = 0.05 with refined zeros (zeros to 150; refined <= 106, original above 106)
P-N3: rms residual drops by at least 3x on every spoke relative to the unrefined sigma = 0.05
      run (rms 2.1e-4 to 4.9e-4).
P-N4: the 120-vs-150 truncation contrast from before (about 100x) remains if refinement is applied to both.
written 2026-12-06T09:42:11Z
