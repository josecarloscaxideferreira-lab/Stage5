# STAGE 6 CALIBRATION ADDENDUM, VERSION 1.4, REVISION 8 (pre-countersignature; NOT COUNTERSIGNED)

Status: final specification for countersignature. Not countersigned. Calibration constants NOT computed. Development verification NOT started. Held-out predictions PROHIBITED until countersignature and recorded freeze.

## 0. Version history
- Draft (retained unchanged): STAGE6_CALIBRATION_ADDENDUM.md, sha256 217615e8f1c54b4e007c4e17fb0cc2dacaabda25ab6f4657e7f339584ffe8432.
- Version 1.0 (retained unchanged; superseded before countersignature): sha256 8c0a57580daa1929b1eea4023a337f26b2b4f8b158c03d87dce7b54d3ec0b270.
- Version 1.1 (retained unchanged; superseded before countersignature): STAGE6_CALIBRATION_ADDENDUM_v1.1_FOR_COUNTERSIGNATURE.md, sha256 38f410ae0bbbcb0cfc7d513fa2e7741bb3e2cfc84ec1927bdc8049b287dcd08a.
- Version 1.2 (this document). Changes from 1.1:
  (a) Adds the execution-environment and run-identity specification, which separates code identity (the settings fingerprint) from execution identity (environment record, behavioural self-test, stop conditions). Its full SHA-256 is cited in section 2.
  (b) Records the sandbox reference self-test (13|6 at H = 150, exact match) and the numpy build configuration, both cited with hashes.
  (c) Requires the development run to record Python, numpy, scipy, platform and build configuration, and to pass the self-test before its results are accepted.
  (d) Requires the final calibration report to carry the four evidence categories A to D of the verification scope statement as labelled headings, so that record-level consistency checks are not read as independent reproduction of the numerical computations.
  (e) No change to the eligibility rule, the calibration objective, the constants, the variants, the reporting order, the prohibitions or the relation to the frozen protocol.

- Version 1.2 (retained unchanged; superseded before countersignature): STAGE6_CALIBRATION_ADDENDUM_v1.2_FOR_COUNTERSIGNATURE.md, sha256 a0b8332d521475d673d3667c166530bb318cdc8a452bf28fd09dfa14af6bdee6.
- Version 1.3 (this document). Changes from 1.2:
  (f) Pool schema clarified (section 4A): observed values are required for every class; D and F predictions are required for eligible classes only; excluded classes carry the exact token UNAVAILABLE in both prediction fields.
  (g) Verifier tolerance policy stated explicitly (section 5A).
  (h) The three preserved datasets and their partition are stated (section 4A).
  (i) Any predictor values computed for excluded classes, as a diagnostic, must be separately specified and explicitly non-calibrating (section 9).
  No calibration rule, constant definition, variant, eligibility criterion, reporting order or prohibition has changed.

- Version 1.3 (retained unchanged; superseded before countersignature): STAGE6_CALIBRATION_ADDENDUM_v1.3_FOR_COUNTERSIGNATURE.md, sha256 5e1a8045194db09f3fee43a5d6d2309f93465bbd3e1f1271ae1640ffd9b37531.
- Version 1.4, revision 2 (this document). The v1.4 draft (STAGE6_CALIBRATION_ADDENDUM_v1.4_DRAFT_1_SUPERSEDED.md, sha256 95c6e4752f4a7db54f2eff40d33d51c9ef0c790233e06fb1775cd8f114c57c5e) is retained unchanged and superseded before countersignature. Changes from 1.3:
  (j) A calibration-readiness gate is added (section 4B). Calibration proceeds only if all four conditions hold: A, at least 198 of 247 classes verified eligible (ceiling of 80 percent); B1, every conductor of the frozen manifest has at least one verified eligible class; B2, at least one verified eligible class has is_real True; B3, at least one verified eligible class has is_real False. If any condition fails, calibration stops before any constant is computed, and a readiness report is written.
  (k) The 29-stratum conductor-parity table is retained as a diagnostic, not a gate. The draft used conductor-parity coverage as the gate; that was replaced before countersignature, because a single class in a small stratum could stop calibration.
  (l) The manifest and the pool table record parity as even or odd, and is_real as True or False. The real and non-real categories are is_real, not parity. Even and odd coverage is not a gate in revision 2; this is a decision point (see the pending decisions).
  (m) Sections 4A, 4B and 9 state that the gate governs only whether calibration may proceed. It does not redefine eligibility, the verification criteria or the frozen manifest.
  No calibration rule, constant definition, variant, eligibility criterion or reporting order has changed.

- Version 1.4, revision 3 (this document). The revision 2 document (STAGE6_CALIBRATION_ADDENDUM_v1.4_REV2_SUPERSEDED.md, sha256 b7d7289bb8ee0e1867bb4ebc94c6e43b2fbfdb4bb627b60082f22626525f1a5b) is retained unchanged and superseded before countersignature. Changes from revision 2:
  (n) Exact manifest totals and their implications are recorded (section 4B, revision 3).
  (o) No separate even/odd gate is added, because condition A already implies at least one eligible class of each parity category.
  (p) The final checks are recorded with their hashes (section 2). They are manifest-level and structural, plus one stop-path mechanics test; they produce no calibration output.
  (q) No condition, threshold, eligibility rule, manifest, or calibration rule has changed.

- Version 1.4, revision 4 (this document). Revision 3 (STAGE6_CALIBRATION_ADDENDUM_v1.4_REV3_SUPERSEDED.md, sha256 51d3e0a8438fecaa8e15c32b9d139cb67e498dccf05231775a7375bd9c5c70e5) is retained unchanged and superseded before countersignature. Changes from revision 3:
  (s) CORRECTION. Revision 3 stated that the placeholder numerical values in the conductor-3 stop-path test are never read on a stop path. That was not true of calibration script v1.4, whose pool loader parsed observed values and predictor values before the readiness gate. The statement is withdrawn.
  (t) Calibration script v1.5 evaluates readiness from metadata first, and parses numerical fields only after readiness passes. Script v1.4 is retained unchanged and must not be used to compute constants.
  (u) Verifier v1.5 is self-contained, shares no code with the script, and independently recomputes all six residual columns. It expresses the 80 percent ceiling independently.
  (v) Harness v1.5 passes 218 of 218 synthetic cases, including the stage-ordering, six-column and threshold tests. The stop-path test uses non-numeric tokens, so a parse would change the exit code from 4 to 2.
  (w) No condition, threshold, eligibility rule, manifest or calibration mathematics has changed.

- Version 1.4, revision 5 (this document). Revision 4 (STAGE6_CALIBRATION_ADDENDUM_v1.4_REV4_SUPERSEDED.md, sha256 5ad8d3625981c8bff72b257f0d9932e06b1f30bd8250bac7b8abf44d076c22a9) is retained unchanged and superseded before countersignature. Changes from revision 4:
  (x) CORRECTION to the verifier. Verifier v1.5 accepted a NaN residual: a NaN difference fails every comparison, so the failure branch was skipped, and max() can hide a NaN. A ragged row raised an unhandled exception. Verifier v1.6 rejects non-finite values, fails malformed rows cleanly, and fails closed on any unexpected error. v1.5 is retained unchanged and must not be relied on for residual checks.
  (y) Harness v1.6 passes 241 of 241 synthetic cases. It adds non-finite, ragged, missing-row, empty-file and consistent-wrong-constant controls (NC3). In NC3, residuals and a constant are shifted together so that they stay internally consistent; the verifier rejects them because its recomputation from the raw inputs is independent.
  (z) Predeclared success and null criteria are added (section 10A and SUCCESS_NULL_CRITERIA_v1.0.md). The numerical thresholds and the minimum-size rule are director decisions and are NOT selected in this revision. The criteria must be completed and countersigned before G2.
  No condition, threshold, eligibility rule, manifest or calibration mathematics has changed.

- Version 1.4, revision 6 (this document). Revision 5 (STAGE6_CALIBRATION_ADDENDUM_v1.4_REV5_SUPERSEDED.md, sha256 eae261e50e10bdf763909f7528efffb49811fe9e11a6b45d04e15a8116392bb8) is retained unchanged and superseded before countersignature. Changes from revision 5:
  (aa) CORRECTION to the verifier. Verifier v1.6 accepted a NaN in any supplied constant: the difference was NaN, every comparison with NaN is false, and the check passed. This was reproduced in the source. Infinities were rejected correctly, so no infinity escape exists in the constants path. Verifier v1.7 performs every comparison in Decimal, rejects non-finite values before arithmetic, and rejects non-standard JSON constants when the file is loaded. v1.6 is retained unchanged and must not be relied on for constants checks.
  (bb) Harness v1.7 passes 259 of 259 synthetic cases, each named individually. It adds the nine constant-token cases and tolerance boundaries on both sides of 1e-12.
  (cc) SUCCESS_NULL_CRITERIA_v1.1 replaces v1.0. The H1 rule is described as the protocol describes it: a pre-declared descriptive consistency rule, not a primary test. Decisions D1, D2 and D6 are closed by protocol v5. Decisions D3, D4 and D5 remain director decisions. The standard deviation, the covariance diagnostics, the outcome categories and their interpretations are fixed.
  (dd) Comparison policy v1.7 states the Decimal convention and the harness controls.
  No condition, threshold, eligibility rule, manifest or calibration mathematics has changed.

- Version 1.4, revision 7 (this document). Revision 6 (STAGE6_CALIBRATION_ADDENDUM_v1.4_REV6_SUPERSEDED.md, sha256 97614162f41c89203008c4efe966454b29672ccb8c335b5b35e395969e8e8786) is retained unchanged and superseded before countersignature. Changes from revision 6:
  (ee) CORRECTION (blocking, calibration verifier). Verifier v1.7 did not establish that the pool is the frozen population. A duplicated key together with a missing frozen key kept the row count and was accepted; a parity mismatch and canonical = False were accepted as well. This was reproduced in the source. Verifier v1.8 reconciles the pool with the frozen manifest on keys, duplicates, conductor, parity, is_real, the canonical flag, eligibility consistency and conjugate double counting, and validates the frozen manifest the same way. Harness v1.8 passes 271 of 271, including 12 named population controls. v1.7 must not be relied on for population reconciliation.
  (ff) CORRECTION (test evidence). An earlier statement that the G1 suite had passed from a fresh extraction was not supported: the 39 of 39 result came from a working-directory run. Calibration harness v1.8 and G1 tests v6 were run from a fresh extraction of a pre-release archive. Their logs bind the packaged tools, and the logs are packaged in candidate v6. The earlier reason for excluding the test log, a hash loop, was inaccurate: the log records only tool hashes, so it is now included.
  (gg) G1 verifier v6 states its in-package manifest name as a constant, and the stale v2 and v3 references are removed. Freeze v6 names the snapshot manifest after its own file.
  (hh) Wording of the freeze limitation. The freeze tool reads the manifest by pathname, and it refuses unless those bytes match the hash verified earlier. A path swap therefore cannot substitute different content and pass that gate. The residual limitation concerns provenance (who placed the directory), not content integrity, unless metadata influences a decision. No metadata influences the freeze decision.
  (ii) Success and null criteria v1.2 adds the stratum-share table, makes the one-eighth vote per stratum explicit, and gives non-binding notes on D3 to D5. D1, D2 and D6 remain closed by protocol v5. D3, D4 and D5 remain open.
  (jj) Comparison policy v1.8 records the population reconciliation and its controls.
  No condition, threshold, eligibility rule, manifest or calibration mathematics has changed.

- Version 1.4, revision 8 (this document). Revision 7 (STAGE6_CALIBRATION_ADDENDUM_v1.4_REV7_SUPERSEDED.md, sha256 0334e4ad6bfd87738d722e7a1aa6f9d8052b568401dcb8050f560cb4e19e8a89) is retained unchanged and superseded before countersignature. Changes from revision 7:
  (kk) Identity of the frozen population. The approved class list (DEVELOPMENT_CALIBRATION_CLASS_LIST.csv) has SHA-256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1 and 247 classes. Verifier v1.9 requires these values as arguments, --expected-frozen-sha256 and --expected-count, which must be taken from this record. It refuses any manifest that does not name them. The verifier previously trusted the frozen list named by the manifest it was checking; that gap is closed.
  (ll) Exclusion reasons. Verifier v1.9 checks that every excluded class carries a non-empty exclusion_reason and that no eligible class carries one. Earlier verifier versions did not inspect this field.
  (mm) Harness v1.9 passes 276 of 276 synthetic cases. It was run from a fresh extraction of pre-release archive 9c9c8f1b3fcbab79b2a1437430d0c4e284c54ac5dd553fa16b2249e0b7ea1bbf. Its log records that archive hash and the extraction identity.
  (nn) G1 tools v7. The G1 suite fails if any expected source file is missing, and it no longer substitutes placeholders. Its log (39 of 39) records the same archive hash, zero substitutions and 21 sources checked. Disclosure: the bootstrap extraction contained placeholder bytes for COMPARISON_POLICY_v1.9.md and for the two logs until the runs overwrote the logs. Neither suite reads the policy file.
  (oo) Checklist correction. The checklist line that referred to verifier v1.6 is replaced by a line referring to verifier v1.9.
  No condition, threshold, eligibility rule, manifest or calibration mathematics has changed.

## 1. Relation to the frozen protocol
- Governing documents: Stage 6 protocol v4, amendments v5 and v6, FREEZE_MANIFEST_v2 (sha256 fd07380c6074a37979ee35dc7262f8ee9baaa5022ae106510aa27edb8d7ad44f).
- The primary held-out comparison, its acceptance rules, its reported result and the H1 to H4 criteria are unchanged. The original result is reported first in all outputs.
- This addendum adds prospective secondary sensitivity analyses only.

## 2. Referenced artifacts (full SHA-256)
- Development verification procedure v1.1: DEVELOPMENT_VERIFICATION_PROCEDURE_v1.1.md, sha256 d31d40d8fcde74697859dd5a206b265c789405a82f79f8ef5b040f99e925cc30.
- Development class list (247 canonical primitive classes): DEVELOPMENT_CALIBRATION_CLASS_LIST.csv, sha256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1.
- Traceability table: TRACEABILITY_TABLE_v1.1.csv, sha256 76eb29b1162eaf7d576d9b44c52bf76129dbb73e87bfc25477862698bd07df95.
- Discrepancy log: DISCREPANCY_LOG_v1.1.md, sha256 58a51c73334b9cec7c5a38d6346efc162b77aea9ba4ebb5461d43bf8e8d46ded.
- Verification scope statement: VERIFICATION_SCOPE_STATEMENT_v1.1.md, sha256 b71058d3adccc78b84ebffa18f5e51a351a5c4e4ea6db7070e9f4082cd33cc10.
- Record trace script: trace_records_v1.1.py, sha256 c44cc7514eb4de3fbe85dbf0c468c6576d42ec7f5b51a66d8ea3215b2d9302dc.
- Record trace output: trace_records_v1.1_output.json, sha256 68f5850d4de449e69bfcf1e7ef080ff4fc4a6ed77d875cc8fbd8b4f8180c98ad.
- Code line index: CODE_LINE_INDEX_v1.1.json, sha256 906c1e7d379dd56f64ea3d391cc408ebc2d9379be7962a2473d9d102ffd3a7bf.
- Execution environment and run identity specification: EXECUTION_ENVIRONMENT_SPEC_v1.1.md, sha256 9b4d5b86fb72cb5d3b6badaefc5667b059b68603355ce8c253c1bc06277d3df0.
- Reference self-test (sandbox): REFERENCE_SELFTEST_sandbox_v1.1.json, sha256 aa730fc61e47f54861da8babd9743853ba6ff47582555a63652242cc07393eaa.
- Numpy build configuration (sandbox): NUMPY_BUILD_CONFIG_sandbox.json, sha256 22a4b8d8b85e45a45833740fc9acc275bf92a8f0849f0bafa657725a77a24bf2.
- Final checks (revision 3; manifest-level and structural; no calibration output): FINAL_CHECKS_v1.4.py, sha256 9064f232f242edeb04f0e419c1f1288f5b55c12481353b1c451b590457a15f37; FINAL_CHECKS_v1.4.json, sha256 eb317b8e5ecd24cc52d6c5c56d160f0f677d081d7ac08efd640bd41959c99387 (21 of 21 checks passed).
- Revision 8 artefacts (full SHA-256):
- CALIBRATION_CONSTANTS_SCRIPT_v1.5.py: f5c55cbd6e2043266a9e561b9b5317624c2a4789578bc33d8c22a1a732801391 (calibration script v1.5 (metadata-first; attached as a standalone file))
- CALIBRATION_VERIFY_v1.9.py: 4888bda8b25e148690e99a0cd6c7e3d19aaf324d6c53e3ccbd2c0799eee4782e (independent verifier v1.9 (pinned population identity; exclusion reasons))
- TEST_CALIBRATION_SCRIPT_v1.9.py: ce0dfe1cba6cdd3df5c2860c159e883e709126e39998cd202f929d7ed9a46484 (synthetic harness v1.9 (276 of 276; fresh extraction))
- CALIBRATION_SCRIPT_TEST_LOG_v1.9.json: f31b267ebf5e7739a4ed9c3b6d34b951886b1272715239bb6bda536891eded06 (harness v1.9 log (archive and extraction recorded))
- COMPARISON_POLICY_v1.9.md: 48e118418ed74245e6062991d603c0cb1ca8640ced3bcbc2eb37ccb295792767 (comparison policy v1.9)
- SUCCESS_NULL_CRITERIA_v1.2.md: 2d6cf5032eb70214117ff665ea107c6660e29875ca873a9ce95bcdbd70240048 (success and null criteria v1.2 (D3, D4, D5 open))
- G1_VERIFY_TESTS_v7.json: afe7737509bb7936697eeacff96a9a76102a26eae99b10c8793f372c60c123b0 (G1 test log v7 (39 of 39; zero substitutions; 21 sources))
- Settings fingerprint of the held-out and development runs: 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae.
- Held-out H = 150 dataset (268 records), canonical sha256: e397891541251cc626bb1ca6714868ee353597ca16a854e09100bc3ff209ee83.

## 3. Calibration report: required evidence categories
The final calibration report must label every verification statement with one of the following categories, taken from the verification scope statement:
- A. Recomputed from raw inputs (zero lists, exponents, character construction), independent of stored decisions.
- B. Stored-field consistency: the recorded decision logic applied to recorded contour outputs. Not an independent recomputation of the contour counts or phases.
- C. Limited recomputation of numerical operations: sampled empty-cache recomputations, localisation checks and the evaluator validation. Not every record.
- D. Irrecoverable or unreconstructable historical evidence, including the overwritten driver and the missing settings fingerprint on 107 records.
Statements such as "308 records reconciled" must state which categories they rest on.

## 4. Development eligibility (limitation stated prominently)
- Pool: the 247 canonical primitive development classes in the CSV above.
- Eligibility: a class is eligible if, and only if, its development zero lists pass procedure v1.1 under the frozen numerical settings.
- Eligible means the zero lists passed the specified numerical verification procedure. It does not mean that the zero lists are complete. The procedure cannot exclude zeros in (0, 0.1] (limitation U1), and its counts are numerical, not rigorous (limitation U4).
- Reporting: eligible and excluded counts; exclusions by conductor, parity and reason; the complete pool kept in the audit record; no substitution of excluded classes.
- Exploratory sensitivity (never primary): calibration on all 247 classes without eligibility filtering.

## 4A. Pool schema and data partition (version 1.3)
- Dataset 1 (frozen pool): the 247 canonical classes of the frozen manifest. An observed value O is required for every class.
- Schema (revision 2): the frozen manifest and the pool table record parity as 'even' or 'odd' and is_real as 'True' or 'False'. Both fields must agree between the two tables for every class.
- Dataset 2 (eligible): classes that passed procedure v1.1. D and F predictions are required, finite and positive. Only dataset 2 enters the calibration.
- Dataset 3 (excluded): classes that failed. Each carries an exclusion reason. Both prediction fields must contain exactly the token UNAVAILABLE. Predictor values are not computed or stored for excluded classes as part of the calibration pipeline.
- Datasets 2 and 3 partition dataset 1 without duplicates or omissions. All three datasets, and the partition check, are preserved with their hashes before the constants are computed.

## 4B. Calibration-readiness gate (version 1.4, revision 2)
Adopted prospectively, before any development verification has been run. The gate governs only whether calibration may proceed. It does not redefine eligibility, the verification criteria or the frozen 247-class manifest.
- Condition A (overall eligibility): the number of verified eligible classes must be at least ceil(0.80 x 247) = 198.
- Condition B1 (conductor coverage): every conductor represented in the frozen manifest must have at least one verified eligible class.
- Condition B2 (real-character coverage): at least one verified eligible class must have is_real True.
- Condition B3 (non-real coverage): at least one verified eligible class must have is_real False.
- All four conditions must hold. They are evaluated after verification and before any calibration constant is computed, from the frozen manifest and the pool table.
- If any condition fails: calibration does not proceed. No constant, residual or calibration output is written. A readiness report is written. It contains the four condition results, the failing conductors and categories, a conductor table, a real and non-real table, and the full 29-stratum conductor-parity table with eligible, excluded and total counts and exclusion reasons. The 29-stratum table is diagnostic and is not a gate.
- Under the frozen manifest, B3 is implied by A. The manifest contains 15 real classes and 232 non-real classes, so a set with no non-real class could not reach 198. B3 is kept as an explicit audit check.
- B1 is sensitive to small conductors. The manifest has one conductor with a single class (conductor 3) and 2 conductors with two classes. Under an independence illustration with a per-class failure probability of 0.086, the probability that B1 fails is about 10 percent, against about 48 percent for the earlier 29-stratum gate. This illustrates fragility; it is not a forecast, since failures need not be independent and the development failure rate may differ from the held-out rate. The residual sensitivity of B1 is listed for the director's decision.
- A failed gate is a design outcome. It does not establish that the underlying hypothesis is false. The 80 percent figure is a governance safeguard, not a statistical guarantee of representativeness.
- Once countersigned, the gate may not be relaxed, re-specified, or re-evaluated with altered conditions or thresholds after development results are seen.

### Implications and final checks (revision 3)
- Frozen manifest totals (metadata only): even 123, odd 124 (sum 247); real 15, non-real 232 (sum 247).
- Condition A implies parity coverage. Any eligible set of at least 198 classes contains at least 198 - 124 = 74 even classes and at least 198 - 123 = 75 odd classes. Therefore a separate even/odd gate would add no protection, and parity is reported diagnostically only.
- Condition A implies B3: any eligible set of at least 198 classes contains at least 198 - 15 = 183 non-real classes. B3 is kept as an explicit audit check.
- Condition A does not imply B2. Since there are 232 non-real classes, 198 eligible classes could all be non-real. B2 is therefore not redundant.
- The readiness report maps is_real and parity independently. The category table is keyed by is_real. Structural tests on the manifest with stipulated eligibility confirm that removing all real classes fails B2 while even and odd classes remain eligible, and that removing all odd classes fails A, not a parity gate.
- Conductor-3 stop path. A stipulated failure of class 3|1, its only class, was run end to end on the real identifiers in a temporary directory. Readiness stops (exit code 4); no constants or residuals are written; the other 246 classes keep their eligibility; and the frozen manifest, the pool table and the stop manifest are byte-identical before and after. The temporary numerical fields were non-numeric tokens, so any parse would change the exit code. Under calibration script v1.5, no numerical field is parsed on a stop path. This is a mechanics test, not a verification result. The earlier statement that a stop path never reads placeholder values was incorrect for v1.4 and is withdrawn.

## 5. Calibration objective and normalisation (unchanged from 1.1)
- L_M(chi) = log(O_chi / P_M(chi)), M in {D, F}, over eligible classes with equal weight per canonical class; conjugate pairs counted once.
- alpha_D = mean of L_D; alpha_F = mean of L_F. These are the least-squares intercepts on the log scale.
- alpha_common = (alpha_D + alpha_F)/2. This is the intercept minimising the combined squared log residuals of D and F over the same eligible classes. It is symmetric in D and F.

## 5A. Verifier tolerance policy (version 1.3)
- The independent verifier recomputes the constants and per-class residuals with 60-digit decimal logarithms. It reuses the script's input loaders, which are tested, so its independence lies in the arithmetic, not in parsing.
- Each decimal result is converted to the nearest double and compared with the stored value by absolute difference, with tolerance 1e-12. Stored values are shortest round-trip floats. No other rounding is applied.

## 6. The three variants and reporting order
| Order | Variant | Predictors |
|---|---|---|
| 0 | Original primary (unchanged) | P_D, P_F |
| 1 | Independent calibration | exp(alpha_D) P_D; exp(alpha_F) P_F |
| 2 | Common shift | exp(alpha_common) P_D; exp(alpha_common) P_F |
Each variant has its own table. Disagreement between variants is reported, not reconciled.

## 7. Two questions, reported separately
1. Does calibration improve the absolute accuracy of D or of F?
2. Does the relative advantage of F over D, Delta = e_D^2 - e_F^2, survive calibration?

## 8. Held-out application (after freeze only)
- Held-out eligibility: the 245 held-out classes that passed the original held-out procedure at H = 150.
- Calibrated errors e_M = log(O / P_M^cal); Delta for each variant.
- Decision rule for each secondary variant: the descriptive H1 rule of protocol v5 section E. It does not replace the primary criterion.

## 9. Prohibitions
- No held-out observation may influence eligibility, the calibration sample, constant estimation, the choice of variant, or model selection.
- No intercept or calibration parameter may be estimated from held-out data.
- No additional variant may be introduced after held-out predictions exist.
- The development verification procedure may not be changed for this addendum.
- If the development verification run is too costly, report the constraint and make a new prospective design decision. The eligibility rule may not be relaxed to complete it.
- Predictions for excluded classes are not required for calibration. If predictor values are ever computed for excluded classes as a diagnostic, that must be a separately specified output, explicitly marked non-calibrating, and never read by the constants script.
- The readiness rule of section 4B may not be relaxed, re-specified, or re-evaluated with altered thresholds after development verification results are seen. A failed readiness outcome is reported, not overridden.

## 10. Run identity and execution gate
- The development run must satisfy every requirement of EXECUTION_ENVIRONMENT_SPEC_v1.1.md before its results are accepted. In particular: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; passing self-test on held-out record 13|6 at H = 150; settings fingerprint recorded on every development record.
- Any stop condition in that specification halts the run.

## 10A. Predeclared success and null criteria (version 1.2; three director decisions open)
- The criteria are in SUCCESS_NULL_CRITERIA_v1.2.md (sha256 2d6cf5032eb70214117ff665ea107c6660e29875ca873a9ce95bcdbd70240048). They fix the unit of analysis, the eight conductor strata with their verified counts and shares, the equal one-eighth vote per stratum, the weighting, the H1 rule as a descriptive consistency rule, the standard deviation and covariance definitions, the four outcome categories with a practical-indifference band, and the prospective interpretation of each category.
- Decisions D1, D2 and D6 are closed by protocol v5. Decisions D3 (delta_abs), D4 (d_min) and D5 (joint or single threshold) remain director decisions and are not selected here. The drafter's non-binding notes on them are recommendations only. This addendum cannot be countersigned until D3 to D5 are completed, and the completed criteria document receives its own hash.
- The criteria cannot be changed after held-out predictions are generated or after any held-out Delta is seen.

## 11. Countersignature
Research director: ______________________   Date: __________   Version: 1.4 (revision 8)
Recorded freeze hash: ______________________ (to be filled only after countersignature)

## 12. Freeze checklist
[ ] Procedure v1.1, scope statement and execution specification reviewed
[ ] U1, U2 and U3 accepted as documented limitations
[ ] Development class list hash accepted
[ ] Evidence categories A to D adopted for the final calibration report
[ ] Pool schema clarification (section 4A) and tolerance policy (section 5A) accepted (version 1.3)
[ ] Readiness gate (section 4B, revision 2) accepted (version 1.4), before any development verification
[ ] Success and null criteria (SUCCESS_NULL_CRITERIA_v1.2) decisions D3, D4 and D5 completed and countersigned (section 10A)
[ ] Population reconciliation and pinned identity in verifier v1.9 reviewed (sections ee, kk, ll)
[ ] G1 tools v7 and their fresh-extraction logs reviewed (sections ff, gg, nn)
[ ] Verifier v1.6 code review (residual finiteness and malformed-row handling)
[ ] Even and odd parity coverage: not a gate; implied by condition A (revision 3)
[ ] Decision recorded on B1 sensitivity to the single-class conductor
[ ] Countersignature recorded (version 1.4)
[ ] Development verification run completed under the execution gate (after countersignature)
[ ] Development calculation record completed (after countersignature)
[ ] Constants computed and frozen (after countersignature)
[ ] Held-out prediction code and configuration hashed (after constants frozen)
