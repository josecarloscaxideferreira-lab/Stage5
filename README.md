# Stage 5 reproduction package (modulus 1155)

Purpose: reproduce the frozen Stage 5 predictions and observed statistics from this package alone, and compare them with the frozen results.
This package does not claim independent validation. The same analyst wrote the original code.

## Layout
- frozen/: original frozen files, hash-verified. Never edited. Includes the protocol draft and the original results file.
- zeros5/: zero data for the 20 sampled characters (critical-line zeros up to height 150, both conjugates).
- data/generate_primes.py: generates and verifies all primes <= 1.8e8, writes data/primes_1p8e8.npy.
- reproduce/: path-only reproduction copies of the frozen scripts. DIFF_*.txt shows the exact changes.
- reproduce/predict_reproduced.py: recomputes predictions, S0 and zero-count inputs (zeros and density model only).
- reproduce/observed_reproduced.py: recomputes the observed statistic O-bar (frozen definition, prime powers k <= 3).
- reproduce/analyze_reproduced.py: computes S0 to S4 and compares with frozen values.
- diagnostics/: post hoc sensitivity analyses, clearly labelled, not part of the frozen verdict.
- outputs/: reproduced outputs and comparison_report.md.
- SHA256SUMS.txt: checksums of every file.

## Steps (run from the package root)
1. python3 data/generate_primes.py
2. python3 reproduce/predict_reproduced.py
3. python3 reproduce/observed_reproduced.py
4. python3 reproduce/analyze_reproduced.py
5. python3 reproduce/compare_reproduced.py   (writes outputs/comparison_report.md)

Software used: Python 3.12.3, numpy 2.5.4, scipy 1.18.1.

## Pre-declared tolerances (fixed before the reproduction was run)
- Primes: exact counts pi(10^3)=168, pi(10^6)=78498, pi(10^7)=664579, pi(10^8)=5761455; Miller-Rabin agreement on the sampled integers.
- Predictions (M100, M150, T100, T150, P150, S0): maximum relative difference from the frozen file <= 1e-10.
- Observed O-bar per character: maximum relative difference from the frozen file <= 1e-10.
- S0 to S4 decisions and the S3 count: exact agreement with the frozen decisions.
If a tolerance is exceeded, the discrepancy is reported as is; tolerances are not changed afterwards.

## Known limitations (carried from the protocol and amendment)
- Frozen observed statistic uses prime powers k <= 3. The explicit-formula target is the full sum J(x); the sensitivity to k is in diagnostics/.
- The frozen prediction uses li(10x) - li(x) as denominator, while the frozen observed statistic uses the actual prime count pi(10x) - pi(x). Both are reported in diagnostics/denominator_sensitivity.py.
- Two sampled pairs (ids 1-2 and 7-8) are complex-conjugate characters with identical values; their S3 sign comparisons are degenerate.
- Zeros are found by a critical-line numerical search. Repeating it reproduces the same zeros, but this is not a certificate of zero completeness. RH up to height 150 is assumed.
- The tail beyond height 150 uses the density model (heuristic).
