# Residual at sigma = 0.1 with odd term: results against P-T1, P-T2, P-C1

## P-C1 (code check): PASS
The current arithmetic side (corr_odd.py and descendants) includes prime squares p^2 for all primes p <=
sqrt(1.8e8) = 13416, including p = 9001. The document's concern applies to the older recon_numpy.py
(N_MAX = 2e7, small primes <= 4500), which is consistent for x <= 1e7 but not used at x = 1e8.
Magnitude if squares with p in (4500, 13416] were omitted at x = 1e8: +477 on residue 1 and +412 on
residue 19 (980 squares). Residues 7, 13, 23 are unaffected: prime squares >= 7^2 land only in residues 1 and 19 mod 30.
The document's O(1e3) magnitude is correct; the current code does not omit them.

## Truncation (candidate 1): partly confirmed
rms residual, odd term on, refined low zeros, rms on 500 points:
  spoke | height 110 | height 120 | height 130
    7   | 5.6e-08    | 2.9e-08    | 2.9e-08
   11   | 3.2e-08    | 1.6e-08    | 1.6e-08
   13   | 3.7e-08    | 1.5e-08    | 1.5e-08
   17   | 3.7e-08    | 1.8e-08    | 1.8e-08
   19   | 4.2e-08    | 2.9e-08    | 2.9e-08
   23   | 4.6e-08    | 2.9e-08    | 2.8e-08
   29   | 1.7e-08    | 1.4e-08    | 1.4e-08
Heights 120 and 130 agree within 2%. About half the height-110 residual was truncation. The floor at
heights >= 120 (1.4e-8 to 2.9e-8 absolute) is not truncation.
P-T1 (within 20% of height 110): FAIL as written; the drop is 1.2-2.4x, below the 2x the prediction required.

## Scaling of the floor (P-T2): FAIL against truncation, floor not identified
Log-log slope of rms residual against x, height 130:
  spoke 7: 1.28,  spoke 13: 1.25,  spoke 19: 1.37,  spoke 29: 1.23.
Truncation tails scale like sqrt(x), slope 0.5. The observed slope is about 1.3. Relative to the signal
(which scales like sqrt(x)), the relative residual grows like x^0.8, so the worst relative error is at high x.

## What is attributed and what is not
- Truncation: accounts for the height-110 residual (about half), not the floor at heights >= 120.
- Summation: pairwise vs fsum differ by 2.3e-10 at x = 1e8. Sequential bincount vs pairwise accounts for
  about 2e-8 of the 1.2e-7 residual on spoke 7. Not the main term.
- Phase and Mellin: ruled out earlier (1e-10 and 1e-13).
- Remaining: about 1e-7 absolute at x = 1e8 with slope about 1.3 in x. Not identified.

## Paper numbers
At sigma = 0.1 with refined zeros and the odd term, heights 120 to 130: relative RMS 1.3e-11 to 3.2e-11
over 500 points in [1e5, 1e8]. The height-110 values (2-6e-11) are about 2x truncation-affected and should not be quoted.
The high-x floor grows roughly like x^1.3 in absolute terms and is not attributed.
# Pre-registered before running (residual at sigma = 0.1, height 110, odd term)

P-T1 (truncation): rms residual at TMAX = 120 and 130 (zeros_mixed180.json, odd term) is within
     20% of TMAX = 110 on every spoke. A truncation-limited residual would drop by at least 2x.
P-T2 (scaling): log-log slope of rms residual against x (grid bins) is about 0.5 if the residual
     is a truncation-type term (tail scales as sqrt(x)), and clearly above 0.8 if it scales
     like x. Observed rough values: 2e-9 at x~1e5.4, 1.2e-7 at x~1e7.7, a slope near 0.7.
P-C1 (code check): the arithmetic side in corr_odd.py includes prime squares p^2 for all primes p
     <= sqrt(1.8e8) = 13416, including p = 9001. Including p in (4500, 13416] changes the arithmetic
     side at x = 1e8 by O(1e3) per spoke (document estimate); if the code omitted them the residual
     would be O(1e3), not 1e-7.
written 2026-12-06T12:33:00Z
