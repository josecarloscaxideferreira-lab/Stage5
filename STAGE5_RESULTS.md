# Stage 5 results (frozen protocol; predictions frozen, observed released by user instruction)

Frozen hashes: protocol draft 2cfe7d3a...d8; code 9d4bb7eb...19b3; sample 14c75fe2...33c9; predictions 376b0805...05ef; observed script a630827e...6f70 (run once after hash verification).

| id | d | O-bar | P150 | R150 (primary) | R100 | R150-excl | T150/M150 % | S0 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 0.2443 | 0.2453 | 0.9961 | 0.9965 | 1.0502 | 5.44 | 1.022 |
| 2 | 5 | 0.2443 | 0.2453 | 0.9961 | 0.9965 | 1.0502 | 5.44 | 1.022 |
| 3 | 11 | 0.4029 | 0.3975 | 1.0137 | 1.0134 | 1.0517 | 3.75 | 0.980 |
| 4 | 11 | 0.2961 | 0.2971 | 0.9967 | 0.9951 | 1.0474 | 5.09 | 1.002 |
| 5 | 21 | 1.0270 | 1.0313 | 0.9958 | 0.9963 | 1.0112 | 1.56 | 0.981 |
| 6 | 21 | 0.5200 | 0.5264 | 0.9879 | 0.9872 | 1.0185 | 3.09 | 1.012 |
| 7 | 35 | 0.6905 | 0.6883 | 1.0033 | 1.0033 | 1.0285 | 2.52 | 0.995 |
| 8 | 35 | 0.6905 | 0.6883 | 1.0033 | 1.0033 | 1.0285 | 2.52 | 0.995 |
| 9 | 55 | 1.6331 | 1.6320 | 1.0007 | 1.0011 | 1.0118 | 1.11 | 0.984 |
| 10 | 55 | 0.6938 | 0.6931 | 1.0011 | 1.0006 | 1.0276 | 2.65 | 1.010 |
| 11 | 77 | 1.3939 | 1.3899 | 1.0029 | 1.0029 | 1.0165 | 1.36 | 1.015 |
| 12 | 77 | 2.7580 | 2.7648 | 0.9976 | 0.9974 | 1.0043 | 0.68 | 1.003 |
| 13 | 105 | 2.1758 | 2.1808 | 0.9977 | 0.9974 | 1.0066 | 0.89 | 1.001 |
| 14 | 105 | 3.4259 | 3.4386 | 0.9963 | 0.9965 | 1.0019 | 0.56 | 1.016 |
| 15 | 165 | 2.7920 | 2.7919 | 1.0000 | 0.9999 | 1.0074 | 0.73 | 0.989 |
| 16 | 165 | 3.3837 | 3.4046 | 0.9939 | 0.9936 | 0.9998 | 0.60 | 0.999 |
| 17 | 385 | 4.1409 | 4.1423 | 0.9996 | 0.9992 | 1.0050 | 0.54 | 0.998 |
| 18 | 385 | 4.1579 | 4.1529 | 1.0012 | 1.0012 | 1.0066 | 0.54 | 0.993 |
| 19 | 1155 | 4.2874 | 4.2887 | 0.9997 | 1.0001 | 1.0054 | 0.58 | 0.993 |
| 20 | 1155 | 3.5383 | 3.5196 | 1.0053 | 1.0047 | 1.0124 | 0.70 | 1.002 |

S0 (zeros only, all 20 in [0.90,1.10]): PASS
S1 (all 20 R150 in [0.95,1.05]): PASS; range 0.9879 to 1.0137, median 0.9997
S2 (|R150-R100| < 0.02, subset 1,7,11,15,19): PASS; max 0.00045
S3 (ordering, 10 class pairs, at least 8): PASS; 8 of 10. Pairs (1,2) and (7,8) are complex-conjugate pairs with identical predicted and observed values by construction; their sign comparison is determined by floating-point noise and counts as a mismatch under the frozen rule. Among the 8 non-degenerate pairs, all 8 agree.
S4 (diagnostic): Spearman(T150/M150, log d) = -0.912 (p = 2.2e-08); expected negative: consistent.
Overall (S0, S1, S2, S3): PASS.

## Limits and disclosures
- Sample contains two complex-conjugate pairs (ids 1-2 and 7-8), which have identical values; effectively 18 distinct characters. The protocol did not anticipate this.
- S3 passes at exactly the threshold, and two of its pairs are degenerate. Reported as frozen; not re-scored.
- The tail fraction is 0.54 to 5.44 per cent, so S1 and S2 are only weakly sensitive to the tail; S0 is the test of the tail model.
- Observed computation was run by the analyst who wrote the prediction code; the protocol recommended a third party. The user's instruction 'let's test stage 5' is recorded here as the release.
- The observed script was read but not run before release. It ran without error on first execution; conjugate pairs give identical O-bar, a consistency check on the prime set and character construction.
- Claims are limited to modulus 1155 and the 20-character sample, the averaged statistic over starting points in [1e5, 1e7], and H1 (RH up to height 150, assumed).
