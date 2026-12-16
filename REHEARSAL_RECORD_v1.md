# REHEARSAL RECORD, VERSION 1: CALIBRATION GATE, PASS AND FAIL PATHS (SYNTHETIC PREDICTIONS; NOT SCIENTIFIC RESULTS)

## What was run
Inputs: the frozen 247-class list (DEVELOPMENT_CALIBRATION_CLASS_LIST.csv, SHA-256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1), the historical observation values already stored in it, and SYNTHETIC predictions (P_D = O exp(0.05 z), P_F = O exp(0.01 z), z from seed 20261213). No zeros were computed, no held-out data were read, no development verification was performed, and no predictions were derived from any zero data. Eligibility in this rehearsal is assigned by the script, not by verification.

Conjugate mapping check: is_real agrees with the symmetry condition (conjugate exponent vector equal to the vector itself) for all 247 classes, and no conjugate of a non-real canonical class is present in the pool.

## Pass path
20 synthetic exclusions (seed 7, none conductor 3). Readiness: eligible 227 of 247; minimum 198; A, B1, B2, B3 all true. Calibration script v1.5: exit 0; outputs CALIBRATION_CONSTANTS.json, CALIBRATION_RESIDUALS.csv, READINESS_REPORT.json, RUN_RECORD.json. Residual file: six-column header as specified, 227 rows.
Verifier v1.9 (run on a copy of the calibration output directory, with the pinned frozen-pool hash and count 247): CONSTANTS_AGREE PASS (maximum difference 6.8e-18); RESIDUALS_AGREE PASS (maximum difference 3.7e-16); ELIGIBLE_SET_AGREE PASS; exit 0. The verifier left the constants file unchanged.

## Fail path
Only class 3|1 excluded. Conductor 3 has no eligible class, so B1 fails. Readiness: eligible 246 of 247, A true, B1 false, B2 and B3 true. Calibration script v1.5: exit 4, stderr states the readiness stop with the failing conductor. Outputs: READINESS_REPORT.json and RUN_RECORD.json only. No constants and no residual file were written, and no observed or predicted value was read.

## Correction to the contract
The verifier reads its calibration outputs from the directory given as OUTDIR. That directory must already contain CALIBRATION_CONSTANTS.json, CALIBRATION_RESIDUALS.csv and READINESS_REPORT.json, and the verifier does not create a fresh one. The earlier wording of the contract did not say this. The command for the real run must pass the calibration output directory as OUTDIR. Verifying a fresh empty directory is a usage or input error, and the verifier reports it as a failure.

## What this rehearsal establishes
The calibration gate's pass and fail paths behave as the contract describes. The verifier agrees with the script on constants, residuals and the eligible set, in Decimal arithmetic. The interface and exit codes are exercised end to end.

## What this rehearsal does not establish
Any scientific result. Any property of the development predictions. Any transfer to Stage 6. The synthetic predictions have no connection to D or F.

## What still blocks the real development computation
1. A written director authorisation of G2 that names the route, the observation specification (hash), the development_observed.py hash, the zero inputs, and the configuration. A chat instruction does not satisfy this record.
2. The route itself. Under Option A, G1 must be frozen before G2 starts. Under Option B, the amendment must be signed and in force before G2 starts. Neither condition is met.
3. The observation specification frozen and hashed. The candidate is OBSERVATION_SPEC_CANDIDATE_v1.md and has not been confirmed by the research owner.
4. Development zero computation and verification for 247 classes to height 150, which is a multi-hour job. It must run in checkpointed segments. Whether development zero data already exist has not been checked.

## Status
Rehearsal complete for both gate paths. No route selected. G2 not authorised. No development predictions generated. Stage 6 locked.
