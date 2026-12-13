# D3 SUPPORT RECORD, VERSION 1 (decision support only; no threshold selected)

Purpose: an observation-scale reference for judging whether a proposed absolute improvement threshold is practically meaningful. It is not a calibration of delta_abs, not an estimate of how much D improves on F, and not an estimate of the dispersion of Delta. No predictions, zeros, held-out values or Delta values were used.

## Inputs
- DEVELOPMENT_CALIBRATION_CLASS_LIST.csv, SHA-256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1; 247 rows; columns: conductor and O_full_development (non-empty for all rows).
- Frozen conductor-only model C: log O = a + b log d, from C_model_frozen.json, SHA-256 ece7dd201dc439fc4bcab3a307fa4ae964ef3973be11be77103f6d608fdeb68b. Coefficients at full precision: a = -1.6207592431817355; b = 0.4652315876463268. The model file records r2_log_scale = 0.7535756077399652; training_file_sha256 and records_file_sha256 are recorded within that file.

## Results (computed from frozen inputs only)
- Baseline mean squared log error, all 247 classes, frozen coefficients at full precision: 0.1339017351.
- Residual standard deviation (divisor n - 1): 0.3667 (reported to four places).
- Coefficient of determination, sum-of-squares route with frozen coefficients and numpy least squares: 0.753576. The three-place value 0.754 recorded earlier is this number rounded.
- The two computation routes agree to ten decimal places for the baseline mean squared error.

## Scope and limits
- The statistic is computed over all 247 development classes. Eligibility depends on G2 verification and is not yet known, so no subset is applied.
- The statistic describes the frozen baseline's error on the observation scale. It does not describe how much D improves on F, and it is not the dispersion of Delta.
- Using it as an absolute threshold for the held-out population assumes that the development baseline error is a useful practical scale there. That transfer is an assumption, not a finding.
- The statistic cannot be used to claim that a particular delta_abs is empirically calibrated.

## Threshold status
No numerical threshold is selected in this record. A multiplier applied to the baseline mean squared error is a director's decision; see PENDING_DIRECTOR_DECISIONS_v11.md for the recommendation received, which is not adopted here.
