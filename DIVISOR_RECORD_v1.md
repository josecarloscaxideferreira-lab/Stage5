# DIVISOR RECORD FOR THE BASELINE ANCHOR, VERSION 1 (recommendation recorded; NOT adopted)

## The definition at issue
The anchor is the frozen conductor-only model's mean squared log error on the 247 development classes. Residuals are r_i = log O_i - (a + b log d_i), natural logarithms, with a and b from ANCHOR_INPUT_C_model_frozen.json. The residual sum of squares is 33.0737285805. The divisor is part of the definition of the anchor, and it must be declared before the multiplier is adopted.

## Three conventions, all computed by ANCHOR_SENSITIVITY_v1.py
| Divisor | Meaning | Baseline | Anchor at c = 0.05 |
|---|---|---|---|
| n = 247 | Population mean squared residual; descriptive | 0.1339017351 | 0.0066950868 |
| n - 1 = 246 | Sample variance of the residuals (the mean residual is zero, so no centring changes it) | 0.1344460511 | 0.0067223026 |
| n - 2 = 245 | Classical unbiased estimator of the error variance for a two-parameter linear model | 0.1349948105 | 0.0067497405 |

Relative change from n: n - 1 is +0.4065 percent; n - 2 is +0.8163 percent.

## Terminology correction
The earlier phrase "degrees-of-freedom-adjusted mean squared residual" is accurate for n - 1, but it needs qualifying. The mean residual is zero (-2.5 x 10^-15), so n - 1 is the conventional sample variance of these residuals. Neither n nor n - 1 is the unbiased estimator of the model's error variance; for a two-parameter linear model that is n - 2.

## In-sample caveat
The frozen C model was fitted on the same 247 classes, so these residuals are in-sample. The in-sample error is slightly optimistic, and the size of the optimism is of the order of the parameter count divided by n. The divisor n - 2 is the usual correction for fit optimism in the variance estimate. Using the in-sample baseline makes the threshold slightly easier to meet, not harder, because a smaller baseline gives a smaller delta_abs.

## Recommendation received (not adopted)
Use division by n. The rationale recorded: the 247 classes are the defined development population for this calculation; the quantity is a descriptive mean squared prediction error; and the anchor keeps the direct reading of average squared log error per development class. The alternatives remain documented here as sensitivity calculations and are not discarded.

## For the external reviewer (in addition to ANCHOR_EXTERNAL_CHECKLIST_v1.md)
- Reproduce the residual sum of squares, 33.0737285805, from the class list and the model file.
- Confirm the mean residual is zero within floating-point error. This supports the statement that n - 1 is the sample variance of the residuals.
- Confirm the three divisor values above.
- Confirm that the in-sample caveat is stated, and that the reviewer agrees with the choice of divisor after considering the three conventions.

## Declaration (director)
Divisor adopted: ____________ (n, n - 1 or n - 2)     Justification: ______________________________     Date: __________

## Status
No divisor, multiplier, D4, D5 or sequencing route is adopted by this record. Criteria v1.2 is unchanged. G2 is not authorised.

## Hashes
- ANCHOR_SENSITIVITY_v1.py: bb322d4667b4d86155e0d953dec168753746dddca35fafab0f4a3fedb96ed4d5
- ANCHOR_SENSITIVITY_OUTPUT_v1.json: f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6
