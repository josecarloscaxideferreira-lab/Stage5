# AUDIT REPRODUCIBILITY SUPPLEMENT, VERSION 1 (pilot sensitivity analysis)

Scope. Documentation of what the pilot sensitivity analysis verifies and what a clean checkout needs. No statistical result is changed. The pilot remains indicative, and Stage 6 remains locked.

## 1. Disclosure about version 4
THEORY_SENSITIVITY_v4.py verified the SHA-256 of the pilot output only. It did not verify the 20 zero files it reads, and it did not read PILOT_INPUT_MANIFEST.sha256. The audit record's sentence that every analysis was produced from the pinned inputs was therefore stronger than the script enforced.

## 2. What version 5 does
THEORY_SENSITIVITY_v5.py reads INPUT_MANIFEST_SENSITIVITY_v5.sha256, which lists exactly the 21 files the script consumes: the pilot output and the 20 zero files. The script first checks the manifest against a pinned SHA-256, then checks every listed file, and refuses to run on any missing file, any mismatch, or any count other than 21. A test that appended one byte to a zero file was refused.

Manifest SHA-256: ae5414303592b11d0414791961c002ca71143fe781f76cd21120807f231d0493.
Verified inputs: 21.

## 3. Output identity
With all fields except the added input-verification record, THEORY_SENSITIVITY_v5_OUTPUT.json is identical to THEORY_SENSITIVITY_v4_OUTPUT.json. The pooled beta, its sensitivity ranges and bootstrap, the within-conductor values, and r with its components are unchanged.

## 4. Requirements for a clean checkout
The sensitivity result is reproducible only if the following are committed together at the repository root, or retained externally with the hashes above:
1. inputs/pilot_cross_terms_1155_development.json and inputs/zeros5/char_01.json to char_20.json;
2. INPUT_MANIFEST_SENSITIVITY_v5.sha256;
3. THEORY_SENSITIVITY_v5.py and its output;
4. THEORY_INPUTS_pilot_v5.tar.gz, which contains items 1 to 3 and the pilot script.

The branch as inspected did not contain the inputs directory or the archive, so a clean checkout could not run the script. That is a packaging gap, not a statistical defect, and the owner must commit the files.

## 5. Not required for the sensitivity analysis
The 39 MB prime table is needed only to regenerate the pilot output. That regeneration is recorded in AUDIT_RECORD_PILOT_v1 section A, with the prime table's hash. It is not needed to run the sensitivity script.

## 6. Status
Executed in the sandbox only. Not executed by the reviewer. Statistical conclusions are as stated in AUDIT_RECORD_PILOT_v3. The withdrawal of c = 0.05 stands pending director review. Criteria v1.2 is unchanged. G2 is not authorised.
