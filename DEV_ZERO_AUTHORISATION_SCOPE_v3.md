# SCOPED AUTHORISATION: DEVELOPMENT ZERO VERIFICATION (DRAFT FOR DIRECTOR ENTRY; NOT AUTHORISED UNTIL SIGNED)

## What is authorised (if entered)
Zero verification for the 247-class development population, using DEV_RUNNER_PACKAGE_v1 exactly as identified below. The 236 pending classes are to be processed. The 11 existing records are carried forward unchanged.

## Identifiers (SHA-256)
| Item | SHA-256 |
|---|---|
| Development runner package archive | `ead242653cf0e55d8b50850b1f02d28bd602d6b8f87ef625ef9a2eacc1510e5d` |
| Package manifest (MANIFEST_v1.json) | `6e7954aa6427a0a6b379150a286dde8f2735c2e6c87115ada24c91c951864610` |
| Runner (dev_verify_run.py) | `b5d53c15ec9fefdb1e4da17cedcd90e35d50f32d4f9e25952db9982ec69fc98b` |
| Zero routine (zeros_v2.py, package copy) | `b59851a279cef9b2f02ec63247e5f520b6c1dc6249384cd0b04a1546f2789dc5` |
| Stage 5 character module (stage5_code.py) | `9d4bb7eb7d657b10e34658dd7a42f14a40ddf02c3d130ed1c82de578363619b3` |
| Development class list (247 classes) | `f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1` |
| Runtime validation report | `0b9e49ea6feec46af1fe0ad7e18e02b91ff757f8526da6676f2f17cd4a89be4b` |

## Outputs
One record per class in records/, with zeros, status and reasons. SUMMARY.json with attempted, completed, pending and failure counts. RECORDS_SHA256.txt listing every record's hash. Failures and pending classes are reported, not removed.

## What is NOT authorised
- Observed values or predictions (P_D, P_F).
- Comparison statistics of any kind, including Delta, r or any D versus F measure.
- Calibration, readiness judgements used to set thresholds, or any calibration constants.
- No held-out data or held-out jobs may be accessed or processed. The held-out pipeline module must not be imported or executed. Only the development-local verification functions contained in the identified package may be executed, and only against the development population.
- Selection of a route, the D3 rule, the normalisation entry, or any change to criteria.
- Freezing of the G1 or G2 records.

## Status of this authorisation
This is a development-only, computation-scope authorisation. It is not the G2 authorisation record, it is not a freeze, and it does not adopt any director decision. Its revocation at any time leaves all outputs retained.

## Disclosures (read before entering)
- The 11 existing records were produced in the sandbox before any scoped entry, under the general instruction "Just do your best. Let's continue". The director's entry below decides whether they count toward the population.
- The runtime validation (PACKAGE_VALIDATION_v1) executed the held-out pipeline's verification functions, extracted from source and run in isolation, on three development classes: 3|1, 35|1.1 and 105|1.1.1. No held-out data were read and no held-out class was processed. Those in-memory validation results are not records and are not counted in SUMMARY.json.
- The package README inside DEV_RUNNER_PACKAGE_v1 still uses the word "frozen" for the 247 classes. The package was not re-issued, so that the identifiers above stay stable. That word is historical and does not change what is authorised.

## Changes in version 3
Version 3 changes only the held-out exclusion bullet, so that the permitted computation and the prohibition are unambiguous. Version 2 is superseded.

## Wording correction
Version 2 replaces the phrase "247 frozen development classes" with "247-class development population". Nothing else in the scope changes. Version 1 is superseded.

## Director entry
I authorise the scope above.   Name: ______________________   Signature or authenticated identifier: ______________________   Date (UTC): __________
Include the 11 existing records in the population accounting: yes / no   ______
