# FRESH-CLONE VERIFICATION RECORD: TEMPLATE, VERSION 1 (for the owner to complete; nothing below is verified until filled in)

Purpose: record the owner's repository-level verification of the anchor package in a form that an independent reviewer can audit. Complete every field from the actual clone. Do not copy the expected values into the observed fields.

## Evidence categories (keep separate; do not combine)
| Category | What it establishes | What it does not establish | Status |
|---|---|---|---|
| A. Sandbox internal reproducibility (temporary-directory dry run) | The staged files match the checksum list, and both scripts reproduce their output hashes in that directory | That the repository contains the files at the intended paths; any owner-side result | Reported pass; not independently verified |
| B. Owner's fresh-clone verification (this record) | The committed repository, cloned fresh, contains the listed files at the listed paths with the listed hashes, and both scripts reproduce the listed output hashes | The formula, the fitting convention or the numerical result | Outstanding |
| C. Independent numerical recomputation | The formula, the fitting convention, the input interpretation and the numerical result | The repository's completeness | Outstanding |
| D. Director decisions | The divisor, multiplier, D4, D5, zero variance and sequencing are adopted | Anything about the computation | Open; not adopted |

A checksum pass proves that the files match the checksum list. It does not prove that every file was committed to its intended path. Category B must check the committed tree, not only the working files.

## Owner record (complete from the clone)
- Repository URL: ______________________________________________
- Branch name: ___________________________________________________
- Clone commit hash (git rev-parse HEAD): ____________________________________________
- Clone date and time (UTC): ____________________________________
- Clone directory and operator: ______________________________________________
- Working tree before any script was run (git status --porcelain; expect empty): ______________________________________________
- Committed tree listing (git ls-tree -r HEAD --name-only; paste the relevant entries, including audit/dev_obs.json and audit/development_records.csv): ______________________________________________

## Checksum step (run from the repository root)
- Command: sha256sum -c ANCHOR_PACKAGE_SHA256SUMS.txt
- Output (paste verbatim): ______________________________________________
- Exit code: ________   Expected: 0, with eight lines ending in OK
- SHA-256 of ANCHOR_PACKAGE_SHA256SUMS.txt as committed (expected dad424e4011068f44db9f85f9d4e7c44a28bf93c5237a3d5c6a91ea580e74468): ____________________________________________

## Script steps (run from the repository root)
- python3 ANCHOR_CALCULATION_v1.py; exit code: ________   Expected: 0
  - SHA-256 of ANCHOR_CALCULATION_OUTPUT_v1.json after the run (expected f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078): ____________________________________________
- python3 ANCHOR_SENSITIVITY_v1.py; exit code: ________   Expected: 0
  - SHA-256 of ANCHOR_SENSITIVITY_OUTPUT_v1.json after the run (expected f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6): ____________________________________________
- git status --porcelain after both runs (expect empty, because the regenerated outputs must match the committed bytes): ____________________________________________

## Source cross-check
- Result against audit/dev_obs.json: classes ________ (expected 247); maximum paired difference ________ (expected 0.0)

## Verifier
- Name: ______________________   Role: ______________________   Date (UTC): __________   Signature or authenticated identifier: ______________________

## Reviewer note
This record does not establish the formula, the fitting convention or the numerical result, and it does not adopt any decision. Those belong to categories C and D.
