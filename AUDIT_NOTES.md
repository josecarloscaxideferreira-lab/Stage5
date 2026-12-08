# Stage 5 audit notes (post hoc; the frozen verdicts are unchanged)

1. Prime-power convention. The frozen S' uses prime powers up to k = 3. The explicit formula models the full sum
   J(x) = sum over p^k <= x of chi(p)^k / k. The omitted k >= 4 terms are O(x^(1/4)), not zero.
   Post hoc sensitivity with all k up to 26: modulus 1155 R150 range 0.9865 to 1.0153 (max change 0.5%), S1 unchanged;
   S3 becomes 9 of 10 (a degenerate conjugate pair changes sign on floating-point noise).
   Modulus 630 (Stage 4c): R150 range 0.9942 to 1.0122, S3 10 of 10.
2. Sign of the correction. observed_stage5.py adds (1/2) sum chi(p)^2 and (1/3) sum chi(p)^3, matching the frozen definition of S'.
3. Stale comment. The header of observed_stage5.py says "frozen but not run"; the script was run after release. The header should be corrected.
4. Degenerate pairs. Sample pairs (1,2) and (7,8) are complex-conjugate characters with identical predicted and observed values.
   Their S3 sign comparisons are determined by floating-point noise.
