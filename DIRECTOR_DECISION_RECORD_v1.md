# DIRECTOR DECISION RECORD, VERSION 1
For entry by the director. Nothing in this record is adopted, accepted, authorised or frozen until the director enters and signs it. Recommendations are labelled as such. Criteria v1.2 is in force and is unchanged.

## 0. Current state
- Director decisions: none adopted.
- Acceptances: none recorded.
- G1 freeze: not done. Candidate v7 is not freezable.
- G2: not authorised. No development predictions, no calibration constants, no readiness run, no held-out predictions have been generated.
- Owner commit of the anchor package to branch 1010 and fresh-clone verification: outstanding.

## 1. Reference artefacts (SHA-256 at the time of this record)
| Artefact | File | SHA-256 |
|---|---|---|
| Criteria v1.2 (in force) | SUCCESS_NULL_CRITERIA_v1.2.md | 2d6cf5032eb70214117ff665ea107c6660e29875ca873a9ce95bcdbd70240048 |
| Calibration verifier v1.9 | CALIBRATION_VERIFY_v1.9.py | 4888bda8b25e148690e99a0cd6c7e3d19aaf324d6c53e3ccbd2c0799eee4782e |
| Calibration script v1.5 (no pin arguments) | CALIBRATION_CONSTANTS_SCRIPT_v1.5.py | f5c55cbd6e2043266a9e561b9b5317624c2a4789578bc33d8c22a1a732801391 |
| Harness v1.9 log (276 of 276) | CALIBRATION_SCRIPT_TEST_LOG_v1.9.json | f31b267ebf5e7739a4ed9c3b6d34b951886b1272715239bb6bda536891eded06 |
| G1 tests v7 log (39 of 39) | G1_VERIFY_TESTS_v7.json | afe7737509bb7936697eeacff96a9a76102a26eae99b10c8793f372c60c123b0 |
| G1 candidate manifest v7 (not freezable) | G1_FREEZE_CANDIDATE_MANIFEST_v7.json | 813d7e63d9709bf23f88f9da10678bb82156d104b1d9132ce80383bba228b38e |
| Addendum revision 8 (not countersigned) | STAGE6_CALIBRATION_ADDENDUM_v1.4_FOR_COUNTERSIGNATURE.md | bddb315f6ad728032b1c506a4a7cdf7d79178d8ee265a2a07532a759ba092a6c |
| Development class list (247) | DEVELOPMENT_CALIBRATION_CLASS_LIST.csv | f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1 |
| Frozen C model (copy) | ANCHOR_INPUT_C_model_frozen.json | ece7dd201dc439fc4bcab3a307fa4ae964ef3973be11be77103f6d608fdeb68b |
| Anchor calculation script | ANCHOR_CALCULATION_v1.py | 8e4ea013fcd5c15ebc1cb7de8dab78f3b650bbec90dd00ee4b11ca26a0333a44 |
| Anchor calculation output | ANCHOR_CALCULATION_OUTPUT_v1.json | f02254c125d0921f923e8e2e9a52e5865dd5bfcbc51bd2b4a09f5e9f54bf7078 |
| Anchor sensitivity output | ANCHOR_SENSITIVITY_OUTPUT_v1.json | f441450fb20678d66eb3796913477af37d92f04236072fd5c593eb82859e2db6 |
| Anchor checksum list (commit package) | ANCHOR_PACKAGE_SHA256SUMS.txt | dad424e4011068f44db9f85f9d4e7c44a28bf93c5237a3d5c6a91ea580e74468 |
| Anchor reproducibility record v3 | ANCHOR_REPRODUCIBILITY_v3.md | 0c05aaeb13cd09ef8a7003653851cad7aa6e50fce16c155ba6fbb7b08819b271 |
| Fresh-clone template v3 | FRESH_CLONE_VERIFICATION_RECORD_TEMPLATE_v3.md | 5b37bd4d229b163e498a2570cc565791580ad24f4c979329ab4d72128d87b4e2 |

## 2. Scientific decisions (six, in dependency order)
The divisor must be decided before the multiplier, because the threshold is the product of the multiplier and the divisor-dependent baseline. The multiplier and delta_abs are therefore one decision, recorded once.

| # | Decision | Options | Recommendation (not adopted) | Director entry | Justification |
|---|---|---|---|---|---|
| 1 | Divisor for the in-sample mean squared log residual | n = 247; n - 1 = 246; n - 2 = 245 | n | ______ | ______ |
| 2 | Multiplier c, giving delta_abs = c x MSE(divisor) | any c > 0 | c = 0.05. Resulting delta_abs: n gives 0.0066950868; n - 1 gives 0.0067223026; n - 2 gives 0.0067497405 | c = ______; delta_abs = ______ | ______ |
| 3 | d_min, minimum standardised effect | any d_min > 0 | 0.2. Independent of the divisor. Sampling reference only, not a significance threshold | ______ | ______ |
| 4 | Joint-threshold rule | both thresholds required; or a single threshold | Both required. Category A requires H1, a positive median, M >= delta_abs and d >= d_min. Category C is the mirror image. Category P uses both bands | ______ | ______ |
| 5 | Zero-variance handling (s = 0) | U (criteria v1.2, section 7); or another rule | U. Descriptive reporting only | ______ | ______ |
| 6 | Sequencing | Option A: fix the threshold before G2 from a frozen baseline anchor; Option B: fix it after development dispersion, which needs a signed amendment and written G2 authorisation | Option A. Option B text remains conditional and is not in force | ______ | ______ |

Note on the count: the list of decisions has six rows because the multiplier and delta_abs are one decision.

## 3. Acceptances (director)
| Item | Proposed acceptance | Limitations to record | Director entry |
|---|---|---|---|
| Calibration verifier v1.9 | Accept | Reviewed at source by the external reviewer. Owner-reported 276 of 276 not re-executed by the reviewer. Pin arguments must come from this record, not from the manifest under test. Population identity is limited to what the pins and manifest establish | ______ |
| Calibration script v1.5 | Accept | Not pin-aware. The verification sequence (freeze template v9, section 4.2) is mandatory and is a procedure requirement, not enforced in code | ______ |
| G1 tools v7 | Accept | Reviewed at source. Owner-reported 39 of 39 not re-executed by the reviewer. The tools cannot establish who placed the package directory; this is a provenance limitation, not a content-integrity failure | ______ |
| Negative-control suites (harness v1.9, 276 of 276; G1 v7, 39 of 39) | Adequate for population identity and numerical controls, with no further expansion unless a defect threatens population identity or numerical correctness | Synthetic controls only. Not a proof that every malformed input or filesystem race is handled | ______ |
| Anchor reproducibility | Choose one: (a) owner's fresh-clone verification (template v3) is a condition of G1 freeze, recommended, since it is one owner step and not further packaging; (b) waive, recording that the anchor is reproducible from sandbox files only | Outstanding: owner commit; external recomputation of formula, fitting convention and numerical result | (a) / (b): ______ |
| Candidate package | Do not accept v7. Accept candidate v8, built after criteria v1.3 is issued and frozen | v7 is superseded by any change to the decisions in section 2 | ______ |

## 4. Gates
Each gate needs the director's written entry. A failed gate stops the sequence and is recorded.

- Gate 1, decisions entered and criteria v1.3 issued. Requires the entries in section 2 and section 3. The preparer then drafts criteria v1.3 from the entered values. Criteria v1.2 is not edited in place.
- Gate 2, G1 freeze of candidate v8. Requires candidate v8 built and verified in a fresh extraction, freeze record template v10 completed, and the anchor condition in section 3 met.
- Gate 3, G2 authorisation. Director's written authorisation for development verification of the 247 classes, with no held-out access and the settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae. Entry: ______
- Gate 4, readiness. Frozen four-condition gate: A, at least 198 eligible verified classes; B1, every conductor has an eligible class; B2, at least one eligible real class; B3, at least one eligible non-real class. Failure exits with code 4, writes only the readiness report, and stops the experiment. The gate is not relaxed.
- Gate 5, calibration constants. Computed by the calibration script v1.5 and then checked by the independent verifier with the production pins, in the sequence of freeze template v9, section 4.2. The constants and their hashes are frozen before any held-out prediction.
- Gate 6, held-out comparison. Held-out predictions are generated only after gate 5 is recorded. The comparison follows criteria v1.3 exactly. Every outcome category is reported, including failures, H1 status, stratum votes, covariance diagnostics, the sample standard deviation and the limitations. No protocol element changes after results are seen.

## 5. Readiness procedure sign-off (director)
The four conditions in gate 4 are the frozen readiness procedure. Sign-off: ______________________   Date (UTC): __________

## 6. Director signature
Name and role: ______________________   Decision date (UTC): __________   Signature or authenticated identifier: ______________________

## 7. What this record does not do
It adopts no decision, accepts no artefact, authorises no gate, freezes nothing and generates no predictions. Its entries are the director's.
