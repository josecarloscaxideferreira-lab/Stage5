# COMPARISON POLICY v1.6 (what the independent verifier establishes, and what it does not)
Supersedes v1.5 (retained unchanged). The verifier is self-contained: it shares no code with the calibration script.
It reports three results on separate lines. Each must pass on its own.

1. CONSTANTS_AGREE: alpha_D, alpha_F and alpha_common in CALIBRATION_CONSTANTS.json agree with values recomputed from the raw inputs with 60-digit Decimal logarithms, within 1e-12 after conversion to the nearest double. alpha_common is recomputed, not assumed to equal (alpha_D + alpha_F)/2.
2. RESIDUALS_AGREE: for every eligible class, all six columns of CALIBRATION_RESIDUALS.csv agree with recomputed values within 1e-12: class_key (exact), log_O, log_P_D, log_P_F, L_D, L_F. Every value must be finite: NaN and infinities fail. A malformed or ragged row fails cleanly, and the failing columns and rows are named. A missing or extra row fails.
3. ELIGIBLE_SET_AGREE: the eligible keys in the residual file, the constants file and the recomputed eligible set are identical. Pool and excluded counts agree. Excluded predictor fields are exactly UNAVAILABLE. The four readiness conditions (A, B1, B2, B3) are recomputed with an independent expression of the 80 percent ceiling and must match READINESS_REPORT.json.

Fail-closed behaviour: any unexpected error is reported as a failure of all three results, with exit 2. A pass is never reported on error.

Not claimed by the verifier:
- That the observed values or predictions are correct. These are upstream inputs, governed by the development verification procedure and the execution gate.
- That any zero list is complete. The limitations U1 to U4 of procedure v1.1 are inherited.
- That the calibration script's readiness logic is correct as code. That is a separate code review.
- Anything about a readiness stop. A stop produces no constants, so all three results are reported as FAIL, with the reason.
- The adequacy of the readiness gate as a representativeness safeguard.
- The consistency of constants, residuals and eligible set with one another beyond their independent recomputation from the raw inputs. A consistent wrong constant is detected because the raw-input recomputation is independent (controls NC3 in the harness).

Reporting rule: the final calibration report states the three results separately, with outcomes and tolerances, and the readiness outcome with all four conditions and the diagnostic table.
