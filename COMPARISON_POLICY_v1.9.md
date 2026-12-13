# COMPARISON POLICY v1.9 (what the independent verifier establishes, and what it does not)
Supersedes v1.8 (retained unchanged). The verifier is self-contained, shares no code with the calibration script, and works in Decimal throughout.

Arithmetic and parsing
- Supplied numbers are parsed from their text by a strict grammar and converted with Decimal(text). Nothing supplied is converted with float().
- Recomputed logarithms are 60-digit Decimal.ln values. Sums and means are Decimal.
- Every supplied and recomputed value must be finite. Non-finite values are rejected before any arithmetic.
- Non-standard JSON constants (NaN, Infinity, -Infinity) are rejected when the constants file is loaded. A constants file containing them fails CONSTANTS_AGREE.
- Tolerance: absolute difference <= 1e-12, as a Decimal comparison, applied to each of the three constants and each of the six residual columns.
- Display only: the maximum difference is formatted as a float for printing. The comparison itself is never made in float.

Three results, reported on separate lines
1. CONSTANTS_AGREE: alpha_D, alpha_F and alpha_common agree with recomputed values. alpha_common is recomputed, not assumed to equal (alpha_D + alpha_F)/2.
2. RESIDUALS_AGREE: for every eligible class, all six columns agree with recomputed values: class_key (exact), log_O, log_P_D, log_P_F, L_D, L_F. Row width is checked before any field is read. Malformed, ragged, missing or extra rows fail, and the failing columns are named.
3. ELIGIBLE_SET_AGREE: the eligible keys in the residual file, the constants file and the recomputed set are identical. Counts and excluded predictor fields (exactly UNAVAILABLE) agree. The four readiness conditions are recomputed with an independent expression of the 80 percent ceiling and must match READINESS_REPORT.json.

Pinned population identity (v1.9): the verifier is run with --expected-frozen-sha256 (the SHA-256 of the approved 247-class list, f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1) and --expected-count 247. Both values come from the reviewed record of the addendum, never from the manifest under test. A manifest that does not name the pinned list or count is refused, and a run without the pins is a usage error.

Exclusion reasons (v1.9): an excluded class must carry a non-empty exclusion_reason, and an eligible class must carry none.

Population reconciliation (v1.8, blocking): the verifier establishes that the pool table is exactly the frozen canonical population, once each. Duplicated keys fail. Missing or unexpected keys fail. Conductor, parity and is_real must match the frozen manifest row by row. canonical must be True. eligible_D and eligible_F must agree and must match status. Excluded predictor fields must be exactly UNAVAILABLE. Conjugate double counting fails. The frozen manifest is validated the same way.

Fail-closed: any unexpected error is reported as a failure of all three results, with exit 2.

Controls in the harness (276 of 276 synthetic cases), each named individually in the log
- NaN, Infinity and -Infinity in each of alpha_D, alpha_F and alpha_common (9 cases).
- Tolerance boundaries: a constant offset of 1e-13 passes; 1e-11 fails. A residual offset of 1e-13 passes; 1e-11 fails.
- Non-finite and malformed residual tokens in each numeric column; ragged short and long rows; non-numeric values; a missing row; an empty file.
- Population controls (v1.8): duplicate-plus-missing substitution, unexpected key, row-count change, parity mismatch, conductor mismatch, is_real mismatch, canonical = False, conjugate double counting, disagreeing eligibility flags, frozen parity differing from the pool, duplicate frozen identifier, and a frozen manifest missing its parity column. Each must be refused with the verifier's inputs-could-not-be-re-derived result.
- Pin and exclusion controls (v1.9): a wrong pinned list hash, a wrong pinned count, a run without pins (usage error), an excluded class without a reason, and an eligible class with a reason.
- NC3: residuals and constants shifted together so that they stay internally consistent. These are rejected, because the recomputation from the raw inputs is independent.

Not claimed by the verifier
- That the observed values or predictions are correct. These are upstream inputs, governed by the development verification procedure and the execution gate.
- That any zero list is complete. The limitations U1 to U4 of procedure v1.1 are inherited.
- That the calibration script's readiness logic is correct as code. That is a separate code review.
- Anything about a readiness stop. A stop produces no constants, so all three results are reported as FAIL, with the reason.
- The adequacy of the readiness gate as a representativeness safeguard.
- Any statistical result. The verifier does not compute Delta, the outcome categories or the success or null criteria.
- That the frozen manifest is the scientifically correct development population. That is a governance decision recorded in the criteria and the addendum. The verifier establishes only that the pool matches the manifest.
