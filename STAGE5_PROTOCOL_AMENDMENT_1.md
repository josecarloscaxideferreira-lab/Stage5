# Stage 5 protocol amendment 1 (documentation and sensitivity; frozen verdicts unchanged)

## 1. Target quantity
The explicit-formula model predicts the full prime-power sum J_chi(x) = sum over p^k <= x of chi(p)^k / k.
The frozen observed statistic used S'(x) = S(x) + (1/2) sum chi(p)^2 + (1/3) sum chi(p)^3, which omits k >= 4.
Definition adopted for future work: target = J_chi (all k). The frozen k <= 3 statistic is retained as the frozen result.

## 2. Frozen results (unchanged, reported as frozen)
Modulus 1155: S0 PASS (20/20); S1 PASS (range 0.9879 to 1.0137); S2 PASS (max 0.00045); S3 PASS (8 of 10, two degenerate conjugate pairs).
Modulus 630 (Stage 4c): S0 PASS (20/20); S1 PASS (range 0.9904 to 1.0127); S2 PASS (max 0.00052); S3 PASS (10 of 10).

## 3. Post hoc sensitivity with all prime powers (not a re-scoring)
Modulus 1155: R150 range 0.9865 to 1.0153 (max change 0.5 per cent, id 12). S1 still passes. S3 9 of 10 (one degenerate pair flips on floating-point noise).
   S2 under full J was not computed.
Modulus 630: R150 range 0.9942 to 1.0122. S1 still passes. S3 10 of 10. S2 under full J was not computed.

## 4. Corrections to earlier summaries
- Modulus 630 frozen ratio upper bound is 1.0127 (earlier summary said 1.010).
- Stage 5 is a pre-registered prediction test with frozen predictions and an analyst-run observed computation. It is not a blind test in the strict sense: the analyst computed the observed values after the predictions were frozen, and the release was given by the user rather than by a third party.
- Stage 4c used observed values already examined in Stage 4b.

## 5. Documentation fix
observed_stage5.py header said "frozen but not run". The corrected header is in observed_stage5_header_corrected.py.
   sha256 original: a630827e114e767a83f900a6136b329d7a94ac3c710c6c7cdc3722c4a3566f70
   sha256 corrected: 98003b9ba30480bb9cc4f86483998d63fe09b133490d3896a1201a06c5aec88a
   code body identical: True
The original file and its checksum are retained.

## 6. Next steps (require approval)
- Third-modulus replication: draft a new protocol with target J_chi (all k), predictions frozen before observed computation, and observed release by a person other than the analyst.
