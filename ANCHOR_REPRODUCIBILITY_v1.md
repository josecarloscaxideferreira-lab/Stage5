# ANCHOR REPRODUCIBILITY RECORD, VERSION 1 (supports D3; selects no threshold)

## What this establishes
- ANCHOR_CALCULATION_v1.py recomputes the development conductor-only baseline from DEVELOPMENT_CALIBRATION_CLASS_LIST.csv and ANCHOR_INPUT_C_model_frozen.json. It refuses to run unless the class list matches its pinned hash and contains 247 classes.
- The output is ANCHOR_CALCULATION_OUTPUT_v1.json. Its fields are: baseline mean squared log error 0.1339017351; coefficient of determination 0.753576; residual standard deviation 0.3667; multiplier_selected null.
- The input model file is a byte-identical copy of /home/claude/Stage5/stage6/C_model_frozen.json, verified by hash.

## Hashes (SHA-256)
- ANCHOR_CALCULATION_v1.py: 03878b0d7defd76fd4a63720ff0c689cedce1faf7bc3d048dbd2ce9c2a914d1c
- ANCHOR_CALCULATION_OUTPUT_v1.json: f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078
- ANCHOR_INPUT_C_model_frozen.json: ece7dd201dc439fc4bcab3a307fa4ae964ef3973be11be77103f6d608fdeb68b
- DEVELOPMENT_CALIBRATION_CLASS_LIST.csv: f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1

## What remains outstanding
- The corroboration so far comes from two internal calculations in the same sandbox. An independent recomputation by a separate party, from the class list and the model file, using the hashes above, has not been done. The result is reproducible; it is not yet independently verified.
- The multiplier c and its justification are not recorded here. The recommended c = 0.05, which gives 0.0066950868 when multiplied by the recorded baseline, is awaiting director adoption.
- Transfer of the development baseline error to the held-out population is an assumption, not a finding.

## Status
No threshold, sequencing route or criteria version is adopted by this record. Criteria v1.2 is unchanged. Criteria v1.3 is not issued. Candidate v8 is not prepared. G2 is not authorised.
