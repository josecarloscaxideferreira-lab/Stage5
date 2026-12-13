# ANCHOR EXTERNAL VERIFICATION CHECKLIST, VERSION 1
For the independent reviewer. A matching output hash establishes only that the same bytes were produced. The reviewer must check the definition, the input interpretation and the numerical result, not merely rerun the script.

## Items to verify
1. Baseline formula. Mean squared log error of the frozen conductor-only model over all 247 classes: (1/n) times the sum of (log O - a - b log d) squared, with natural logarithms, a and b from ANCHOR_INPUT_C_model_frozen.json.
2. Divisor (declaration required before adoption). The script divides by n. Dividing by n-1 instead gives 0.1344460511 rather than 0.1339017351, a difference of 0.407 percent. The 5% threshold moves correspondingly: 0.0067223026 against 0.0066950868. The director must declare the divisor in the record; it is not currently stated in criteria v1.2.
3. Log base. A natural-log refit of the class list reproduces the frozen coefficients (a = -1.620759243182, b = 0.465231587646, against frozen values -1.620759243182 and 0.465231587646). This supports natural logarithms and the same fitting population. The reviewer should confirm this independently.
4. Input interpretation. The conductor column is d, the modulus used by the C model. O_full_development is O, the observed value used for the C model fit. The reviewer confirms both against the source records of the frozen model, not against this record.
5. Population. All 247 development classes, unrestricted by eligibility, which is unknown before G2. The reviewer confirms that no subset is applied.
6. Numerical output. The reviewer recomputes the baseline independently from the class list and the model file, and compares the result with ANCHOR_CALCULATION_OUTPUT_v1.json to the stated precision.
7. Non-selection. The output records multiplier_selected as null. The reviewer confirms that no multiplier is embedded in the calculation.

## What this checklist does not establish
- Whether the anchor is a suitable practical threshold.
- Whether the development baseline transfers to the held-out population.
- Anything about D-versus-F performance.
