# ANCHOR REPRODUCIBILITY RECORD, VERSION 3 (supersedes version 2; selects no threshold, divisor or route)

## Status of branch 1010
Branch 1010 contains the corrected calculation script and the frozen model and class list. It does not yet contain the eight files in the package below, so it is not a complete reproducibility package. The owner must commit them. The sandbox cannot push to GitHub.

## Changes from version 2
1. The calculation script's header now states that divisor n is one specified candidate convention, that this does not constitute the director's adoption of that divisor, and that no multiplier is selected. The computation is unchanged.
2. The source records are listed at the paths the repository must use: audit/dev_obs.json and audit/development_records.csv. The audit/ directory does not exist on branch 1010 and must be created.
3. A standard checksum file, ANCHOR_PACKAGE_SHA256SUMS.txt, lists all eight package files. The committer verifies them with sha256sum -c.

## Package to be committed (repository root; SHA-256 values are in ANCHOR_PACKAGE_SHA256SUMS.txt)
- DEVELOPMENT_CALIBRATION_CLASS_LIST.csv (f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1)
- ANCHOR_INPUT_C_model_frozen.json (ece7dd201dc439fc4bcab3a307fa4ae964ef3973be11be77103f6d608fdeb68b)
- ANCHOR_CALCULATION_v1.py (8e4ea013fcd5c15ebc1cb7de8dab78f3b650bbec90dd00ee4b11ca26a0333a44)
- ANCHOR_CALCULATION_OUTPUT_v1.json (f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078)
- ANCHOR_SENSITIVITY_v1.py (bb322d4667b4d86155e0d953dec168753746dddca35fafab0f4a3fedb96ed4d5)
- ANCHOR_SENSITIVITY_OUTPUT_v1.json (f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6)
- audit/dev_obs.json (63642417f92b5bbd244ff84996967f625cb5b30cbeb61c38b1eaec54ef170caf)
- audit/development_records.csv (2935ed6eb11ab1c1e09cead5d5b4b357aea8171f71936ef0f8f9ab3104d90f55)
- ANCHOR_PACKAGE_SHA256SUMS.txt (dad424e4011068f44db9f85f9d4e7c44a28bf93c5237a3d5c6a91ea580e74468); this file is committed alongside the eight above and is not itself listed in it.

## Commit instructions for the owner
1. Create audit/ at the repository root.
2. Copy the eight files to the paths above. The scripts read the class list and the model from the repository root, so those two must sit beside the scripts.
3. Commit the eight files, the checksum file and this record in one commit, for example: git add audit/dev_obs.json audit/development_records.csv ANCHOR_CALCULATION_v1.py ANCHOR_CALCULATION_OUTPUT_v1.json ANCHOR_SENSITIVITY_v1.py ANCHOR_SENSITIVITY_OUTPUT_v1.json ANCHOR_PACKAGE_SHA256SUMS.txt ANCHOR_REPRODUCIBILITY_v3.md, and commit the class list and model file if they are not already tracked.

## Verification from a fresh clone (required before external review)
1. sha256sum -c ANCHOR_PACKAGE_SHA256SUMS.txt. Expect eight lines ending in OK.
2. python3 ANCHOR_CALCULATION_v1.py. Expect exit code 0, and ANCHOR_CALCULATION_OUTPUT_v1.json with SHA-256 f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078.
3. python3 ANCHOR_SENSITIVITY_v1.py. Expect exit code 0, and ANCHOR_SENSITIVITY_OUTPUT_v1.json with SHA-256 f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6.
4. Source cross-check against audit/dev_obs.json: 247 classes, maximum paired difference in conductor and observation of 0.0.

A dry run of steps 1 to 3 in a fresh directory laid out as above passed in the sandbox. That is internal evidence only. It does not replace the owner's fresh-clone verification.

## What this record establishes
- The calculation script and the sensitivity script refuse to run unless the class-list hash and the model hash match their pinned values, and the calculation script checks the model before reading any coefficient.
- The calculation output is unchanged from version 1 and version 2.
- The checksum file is a standard artefact, so the package can be verified without any new code.

## What it does not establish
- External recomputation of the formula, fitting convention and numerical result by an independent reviewer.
- The suitability of the anchor as a practical threshold, or its transfer to the held-out population.
- Any divisor, multiplier, d_min, D5 or sequencing decision.

## Status
Nothing is adopted. Criteria v1.2 is unchanged. G2 is not authorised.
