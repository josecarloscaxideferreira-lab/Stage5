# ANCHOR REPRODUCIBILITY RECORD, VERSION 2 (supersedes version 1; selects no threshold, divisor or route)

## Status of the GitHub branch
The sandbox that produced these files has no network access, so this record cannot push to branch 1009. The files below must be committed by the repository owner. After committing, the committer should verify the hashes in a fresh clone before any external review. Until then, the GitHub package is not reproducible from its committed files.

## Commit manifest (committer: place every file in the same directory, because the scripts use relative paths)
| File | SHA-256 | Role |
|---|---|---|
| ANCHOR_CALCULATION_v1.py | 7b61be54913b254596cdee10ab8e525020d7e66270285781d357b8ef0142a480 | Calculation; checks the class-list hash and the model hash before reading either |
| ANCHOR_CALCULATION_OUTPUT_v1.json | f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078 | Output of the calculation; byte-identical to the version 1 output |
| ANCHOR_SENSITIVITY_v1.py | bb322d4667b4d86155e0d953dec168753746dddca35fafab0f4a3fedb96ed4d5 | Divisor sensitivity (n, n - 1, n - 2); checks both input hashes |
| ANCHOR_SENSITIVITY_OUTPUT_v1.json | f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6 | Output of the sensitivity calculation |
| ANCHOR_INPUT_C_model_frozen.json | ece7dd201dc439fc4bcab3a307fa4ae964ef3973be11be77103f6d608fdeb68b | Copy of the frozen C model; byte-identical to /home/claude/Stage5/stage6/C_model_frozen.json |
| DEVELOPMENT_CALIBRATION_CLASS_LIST.csv | f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1 | The 247 frozen development classes |
| audit/dev_obs.json (source training file) | 63642417f92b5bbd244ff84996967f625cb5b30cbeb61c38b1eaec54ef170caf | Source records named by the model file; used for the cross-check only |
| audit/development_records.csv (source records file) | 2935ed6eb11ab1c1e09cead5d5b4b357aea8171f71936ef0f8f9ab3104d90f55 | Source records named by the model file; used for the cross-check only |

The two source files are not used by the scripts, which read the pinned class list and model. They are committed so that the class list and the model can be checked against their origin.

## Verification steps for the committer and external reviewer
1. Clone the branch fresh. Run sha256sum on each file in the manifest and compare with the values above.
2. Run python3 ANCHOR_CALCULATION_v1.py. Expect exit code 0 and an output file whose SHA-256 is f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078.
3. Run python3 ANCHOR_SENSITIVITY_v1.py. Expect exit code 0 and the values in ANCHOR_SENSITIVITY_OUTPUT_v1.json.
4. Run the source cross-check (ERRATUM section 4). Expect a maximum paired difference of 0.0.

## What the record establishes
- The calculation and the sensitivity script both refuse to run if either input differs from its pinned hash. The model-file check is now enforced before any coefficient is read, and a tampered model was refused with exit code 2 in a control run.
- The class list matches the source training file exactly: 247 classes, with a maximum paired difference of 0.0 in conductor and observation.
- The output is byte-identical to version 1.

## What it does not establish
- Independent verification of the formula, the fitting convention or the numerical result. That requires the external reviewer's own recomputation.
- The suitability of the anchor as a practical threshold, or its transfer to the held-out population.
- Any multiplier, divisor, d_min, D5 or sequencing decision.

## Status
No threshold, divisor, multiplier or route is adopted. Criteria v1.2 is unchanged. G2 is not authorised.
