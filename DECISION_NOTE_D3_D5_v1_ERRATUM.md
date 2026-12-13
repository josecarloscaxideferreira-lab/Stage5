# ERRATUM TO DECISION_NOTE_D3_D5_v1 (version 1; corrections only)
1. Sample size for the standard-error reference. The note used n = 245, the number of verified primary classes. Correct; retained. Any reference to n = 268 as the sample size is incorrect, because 268 is the canonical count including 23 NOT VERIFIED classes.
2. Formula. The approximate standard error is sqrt((1 + d^2/2)/n), as stated in D4_SUPPORT_RECORD_v1.md. The values are 0.0645, 0.0653 and 0.0678 for d = 0.2, 0.3 and 0.5. The formula is not 1/sqrt(n), and 1/sqrt(268) = 0.0611 is a different quantity.
3. Coefficient of determination. The full value is 0.753576. The earlier three-place value of 0.754 is its rounding.
4. Baseline mean squared log error. The full-precision value is 0.1339017351, from the frozen coefficients in C_model_frozen.json. The earlier value of 0.1339 is its rounding.
5. Zero variance. The criteria (SUCCESS_NULL_CRITERIA_v1.2, section 7) assign outcome U and no other category. The label B1 used in a recommendation is a readiness gate in the calibration procedure, not an outcome category, and is not applied to zero variance.
6. Scope of Option labels. See SEQUENCING_RECORD_v1.md for the mapping between decision-note options and the sequencing routes.
Nothing in this erratum changes a threshold, a sequencing decision or a recommendation.
