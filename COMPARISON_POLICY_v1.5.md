# COMPARISON POLICY v1.5 (what the independent verifier establishes, and what it does not)
Supersedes v1.4 (retained unchanged). The verifier is self-contained: it shares no code with the calibration script.
It reports three results on separate lines. Each must pass on its own.

1. CONSTANTS_AGREE: alpha_D, alpha_F and alpha_common in CALIBRATION_CONSTANTS.json agree with values recomputed from the raw inputs, with 60-digit Decimal logarithms; absolute difference <= 1e-12 after conversion to the nearest double. alpha_common is recomputed, not assumed to equal (alpha_D + alpha_F)/2.
2. RESIDUALS_AGREE: for every eligible class, ALL SIX columns of CALIBRATION_RESIDUALS.csv agree with recomputed values: class_key (exact), log_O, log_P_D, log_P_F, L_D and L_F, each within 1e-12. The header must match. Every eligible class has exactly one row, in sorted order. The result names any column that fails.
3. ELIGIBLE_SET_AGREE: the eligible class keys in the residual file, the constants file and the recomputed eligible set are identical. Pool and excluded counts agree. Excluded predictor fields are exactly UNAVAILABLE. The four readiness conditions (A, B1, B2, B3 of addendum v1.4, section 4B) are recomputed, with the 80 percent ceiling written in an independent expression, and must match READINESS_REPORT.json.

Not claimed by the verifier:
- That the observed values or predictions are correct. These are upstream inputs, governed by the development verification procedure and the execution gate.
- That any zero list is complete. The limitations U1 to U4 of procedure v1.1 are inherited.
- That the calibration script's readiness logic is correct as code. That is a separate code review.
- Anything about a readiness stop. A stop produces no constants, so all three results are reported as FAIL, with the reason.
- The adequacy of the readiness gate as a representativeness safeguard. It is a governance condition, not a statistical one.

Stage ordering (calibration script v1.5): readiness is decided from metadata first. Numerical fields are parsed only after readiness passes. The harness tests this with non-numeric tokens on a stop path, which must exit 4.

Reporting rule: the final calibration report must state the three results separately, with their outcomes and tolerances, and the readiness outcome with all four conditions and the diagnostic table.
