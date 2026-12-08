# C6 pre-registered prediction (as stated in the reviewer document, with a sanity count check)

C6. At sigma = 0.05 with zeros extended to height 180, relative RMS drops by a factor >= 50
    relative to the height-150 run (relRMS 2.6e-7 to 7.2e-7), on every spoke. Pearson rho >= 0.99.

Expected counts of positive ordinates up to T = 180 from N(T) ~ (T/2pi)(log(qT/2pi) - 1):
    conductor 3: about 99;  conductor 5: about 113-114;  conductor 15: about 145.
    Counts must match these to within about 1 (RvM error term).

Estimate recorded before running: truncation tail beyond 180 contributes about 2e-6
absolute residual at x = 1e8 (relRMS about 3e-9). That predicts a drop of roughly 100x.
written 2026-12-06T11:51:48Z
