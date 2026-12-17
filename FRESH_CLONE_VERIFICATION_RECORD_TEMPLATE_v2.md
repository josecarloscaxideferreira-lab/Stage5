# FRESH-CLONE VERIFICATION RECORD: TEMPLATE, VERSION 2 (supersedes version 1; for the owner to complete; nothing below is verified until filled in)

Purpose: record the owner's repository-level verification of the anchor package in an order that an independent reviewer can audit. Complete every field from the actual clone. Do not copy expected values into observed fields.

## Evidence categories (keep separate)
| Category | What it establishes | What it does not establish | Status |
|---|---|---|---|
| A. Sandbox internal reproducibility (temporary-directory dry run) | Staged files match the checksum list; both scripts reproduce their output hashes in that directory | That the repository contains the files at the intended paths; any owner-side result | Reported pass; not independently verified |
| B. Owner's fresh-clone verification (this record) | The committed repository, cloned fresh, contains the listed files at the listed paths with the listed hashes, and both scripts regenerate the listed output bytes | The formula, the fitting convention or the numerical result | Outstanding |
| C. Independent numerical recomputation | Formula, fitting convention, input interpretation and numerical result | Repository completeness | Outstanding |
| D. Director decisions | Divisor, multiplier, D4, D5, zero variance and sequencing are adopted | Anything about the computation | Open; not adopted |

A checksum pass proves that files match the checksum list. It does not prove that every file was committed to its intended path.

## Acceptance sequence (complete in this order; do not skip or reorder)

### Step 1. Clone commit and clean pre-run working tree
- Repository URL: ______________________________________________
- Branch name: ___________________________________________________
- Clone commit hash (git rev-parse HEAD): ____________________________________________
- Clone date and time (UTC): ____________________________________
- Clone directory and operator: ______________________________________________
- git status --porcelain before any command that writes to the tree (expect empty): ______________________________________________

### Step 2. Required files and paths against ANCHOR_REPRODUCIBILITY_v3.md
- git ls-tree -r HEAD --name-only (paste the entries for the eight package files, the checksum file, and audit/dev_obs.json and audit/development_records.csv): ______________________________________________
- Each of the following present at the stated path, and no other path listed in the record: ANCHOR_CALCULATION_v1.py; ANCHOR_CALCULATION_OUTPUT_v1.json; ANCHOR_SENSITIVITY_v1.py; ANCHOR_SENSITIVITY_OUTPUT_v1.json; DEVELOPMENT_CALIBRATION_CLASS_LIST.csv; ANCHOR_INPUT_C_model_frozen.json; ANCHOR_PACKAGE_SHA256SUMS.txt; audit/dev_obs.json; audit/development_records.csv. Result: ______________________________________________

### Step 3. Checksum check (from the repository root; includes the committed output files)
- Command: sha256sum -c ANCHOR_PACKAGE_SHA256SUMS.txt
- Output (verbatim): ______________________________________________
- Exit code: ________   Expected: 0, with eight lines ending in OK
- SHA-256 of ANCHOR_PACKAGE_SHA256SUMS.txt as committed (expected dad424e4011068f44db9f85f9d4e7c44a28bf93c5237a3d5c6a91ea580e74468): ____________________________________________

### Step 4. Run both scripts, with the committed outputs moved aside first
A committed output can survive a run that never wrote it, so the outputs are moved aside before the scripts run. A regenerated file must then exist to be counted.
- Move aside (outside the repository, or into a directory that is not tracked): ANCHOR_CALCULATION_OUTPUT_v1.json and ANCHOR_SENSITIVITY_OUTPUT_v1.json. Location: ______________________________________________
- python3 ANCHOR_CALCULATION_v1.py; exit code: ________   Expected: 0
- python3 ANCHOR_SENSITIVITY_v1.py; exit code: ________   Expected: 0

### Step 5. Generated outputs against the committed expected hashes
- ANCHOR_CALCULATION_OUTPUT_v1.json exists after the run: ________   SHA-256 (expected f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078): ____________________________________________   Match with the moved-aside copy: ________
- ANCHOR_SENSITIVITY_OUTPUT_v1.json exists after the run: ________   SHA-256 (expected f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6): ____________________________________________   Match with the moved-aside copy: ________
- Source cross-check against audit/dev_obs.json: classes ________ (expected 247); maximum paired difference ________ (expected 0.0)

### Step 6. Post-run working-tree status
- git status --porcelain after both runs (expect empty). This counts as evidence only if Steps 2, 3, 4 and 5 all pass: the outputs are committed, the scripts exited 0, the regenerated outputs exist, and their hashes match the committed expected hashes byte-for-byte. A clean status without these conditions shows nothing: it may mean the scripts did not write the outputs.
- Result: ______________________________________________
- Conclusion (pass, or the first failed step): ______________________________________________

## Verifier
- Name: ______________________   Role: ______________________   Date (UTC): __________   Signature or authenticated identifier: ______________________

## Reviewer note
This record does not establish the formula, the fitting convention or the numerical result, and it does not adopt any decision. Those belong to categories C and D.
