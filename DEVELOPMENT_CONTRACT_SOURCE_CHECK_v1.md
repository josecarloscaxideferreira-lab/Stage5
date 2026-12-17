# DEVELOPMENT CONTRACT: SOURCE CHECK OF CALIBRATION SCRIPT v1.5 (version 1)

Scope. Source inspection of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py (SHA-256 f5c55cbd6e2043266a9e561b9b5317624c2a4789578bc33d8c22a1a732801391). Interface verification only. The script was not executed against any development contract, and no development data were generated. This is not execution certification.

## Verified against the source
- Pool table header: exactly the 13 names in POOL_COLUMNS, as a set and in count (line 150). Extra or missing columns are refused.
- canonical must equal the string True on every row (lines 162 and 163).
- status must be VERIFIED or NOT VERIFIED. The two eligibility flags must agree with each other and must equal (status == VERIFIED).
- An eligible row must have an empty exclusion_reason. An excluded row must have a non-empty one.
- Row count must equal expected_count from the manifest. Duplicate class_key values and missing frozen keys are refused.
- conductor, parity and is_real must match the frozen manifest for every key (lines 174 and 175).
- Numerical fields are parsed only after readiness passes (attach_numerics is stated as Stage B only).
- Readiness: minimum_eligible(n) is (4n + 4) // 5, which gives 198 for n = 247. Conditions are A (overall eligibility at least the minimum), B1 (every conductor in the frozen pool has at least one eligible class), B2 (at least one eligible real class) and B3 (at least one eligible non-real class). The conductor-parity table is diagnostic and is not a gate.
- Exit codes: 0 (OK), 2 (refused), 3 (usage), 4 (readiness stop; only READINESS_REPORT.json is written).
- Conductor 3 has one class, 3|1. If it is not eligible, conductor 3 has no eligible class and B1 fails. The protection is automatic, with no special case.

## Correction to the contract's conjugate rule
The contract said that conjugate keys must not also appear as class keys. The source is narrower. Line 205 reads: if r.conj differs from r.key and r.conj is in the pool, refuse as double counting.
- Self-conjugate rows, including every real character with conjugate_key equal to class_key, are exempt. v1.5 does not reject them.
- Two non-self conjugate rows that are both present in the pool are refused, because each one's conjugate key is found in the pool.
The correct contract rule is therefore: for real characters, conjugate_key equals class_key; for non-real canonical rows, conjugate_key is the key of the conjugate class, and that key must not appear as another row's class_key.

## Not verified by v1.5
- That conjugate_key is the true conjugate under the frozen character convention. The frozen pool carries no conjugate column, so v1.5 cannot check the mapping against the frozen manifest.
- Symmetry of the mapping, and agreement with the zero data. These need an independent check that uses the zero lists, as in the pilot conjugacy test (AUDIT_RECORD_PILOT_v2, section 1).
- That the observed and predicted values are correct. v1.5 only checks their form.

## Status
Interface and readiness logic: source-verified. Conjugate mapping: correct in the script for real characters, and its truth must be checked independently. Execution: not performed.
