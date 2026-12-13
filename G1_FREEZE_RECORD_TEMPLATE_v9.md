# G1 FREEZE RECORD, TEMPLATE VERSION 9 (UNSIGNED; NOT FROZEN; NOT FREEZABLE YET; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE_v8.md (sha256 037aee63db689a9740039915b415ece1b6f2d7a9cbf76406b3685530b20dae6a; retained unchanged). Version 9 corrects the provenance wording in section 3 of version 8 and adds the calibration verification sequence. Nothing here is a signature, approval or freeze until completed and signed by the named people.

## 0. Blocking conditions
- Success and null criteria v1.2 (SUCCESS_NULL_CRITERIA_v1.2.md, sha256 2d6cf5032eb70214117ff665ea107c6660e29875ca873a9ce95bcdbd70240048): D3 and D5 are OPEN, and D4 is open. Completing any of them changes the package and requires a new candidate manifest. D1, D2 and D6 are closed by protocol v5.
- Sequencing of D3 is an open programme decision (section 4.4). Until it is recorded, D3 cannot be completed.
- Code review of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py and CALIBRATION_VERIFY_v1.9.py: not completed.
- Review of G1_VERIFY_MANIFEST_v7.py, G1_FREEZE_v7.py, G1_VERIFY_TESTS_v7.py and both logs: not completed.
- Addendum revision 8 (sha256 bddb315f6ad728032b1c506a4a7cdf7d79178d8ee265a2a07532a759ba092a6c): not countersigned.

## 1. Candidate, archive and tools (full SHA-256)
- Candidate manifest v7: G1_FREEZE_CANDIDATE_MANIFEST_v7.json, exact-bytes SHA-256 813d7e63d9709bf23f88f9da10678bb82156d104b1d9132ce80383bba228b38e (proposed; to be recomputed independently; 21 entries)
- Single-file archive, manifest at top level and 21 entries under package/: G1_PACKAGE_REVIEW_v7.tar, SHA-256 8df9b1ee8a3049ffe2350dba9768e16698923acfa2d8165b01d86ea6c2f9e35d (recomputed on 1009 review; matches the recorded value)
- Candidate verification record: G1_CANDIDATE_V7_VERIFICATION_RECORD.json, SHA-256 d052550cc77ba5ba32aaca594163f5747ed6ebe0b492cdf732cb485bd0335fb9
- Verifier v7: G1_VERIFY_MANIFEST_v7.py, SHA-256 822f83e988e8baf2ffc9f6ead58c0d8a5263783fd3ec772a1d1da20c6b625d67
- Freeze tool v7: G1_FREEZE_v7.py, SHA-256 60f0bd3d8fd9249cc612815b52b57f07301d5e84a62b329eed620c4a37fc80f3
- Tests v7: G1_VERIFY_TESTS_v7.py, SHA-256 d157d8704843e93a95b96eafe3b76ae0fb6efcaaf5ff87e6d5428f71eb1046da; log G1_VERIFY_TESTS_v7.json, SHA-256 afe7737509bb7936697eeacff96a9a76102a26eae99b10c8793f372c60c123b0 (39 of 39; zero substitutions; 21 sources; bootstrap archive 9c9c8f1b3fcbab79b2a1437430d0c4e284c54ac5dd553fa16b2249e0b7ea1bbf)
- Calibration verifier v1.9, SHA-256 4888bda8b25e148690e99a0cd6c7e3d19aaf324d6c53e3ccbd2c0799eee4782e; harness v1.9, SHA-256 ce0dfe1cba6cdd3df5c2860c159e883e709126e39998cd202f929d7ed9a46484; harness log, SHA-256 f31b267ebf5e7739a4ed9c3b6d34b951886b1272715239bb6bda536891eded06 (276 of 276; same bootstrap archive)

## 2. Production pins for the independent calibration verifier (supplied from this record, never from the manifest under test)
- --expected-frozen-sha256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1   (the approved 247-class list, DEVELOPMENT_CALIBRATION_CLASS_LIST.csv)
- --expected-count 247
- Example: python3 CALIBRATION_VERIFY_v1.9.py MANIFEST.json OUTDIR --expected-frozen-sha256 f5ec041d392008fe4847e5f8649680717053074d4e0a6c3dc066a59f23f1c8e1 --expected-count 247

## 3. Integrity chain for the logs (corrected wording)
- Bootstrap run: the calibration harness and the G1 suite were run from a fresh extraction of pre-release archive 9c9c8f1b3fcbab79b2a1437430d0c4e284c54ac5dd553fa16b2249e0b7ea1bbf. Each log records that archive hash. The G1 log records zero substitutions.
- What the bootstrap archive contained: placeholder bytes for COMPARISON_POLICY_v1.9.md and for the two logs. The two logs were overwritten by the runs. Neither suite reads the policy file.
- What is unchanged: the tested tool bytes. Each log records the hashes of the tools it tested, and the final extraction of candidate v7 checks those hashes against the packaged tools.
- What differs between the bootstrap archive and the final package: the contents as well as the layout. The final package contains the completed comparison policy and the completed test logs, and the final archive has the manifest at top level and the tools under package/. Version 8 stated that the difference was layout alone; that statement is withdrawn.
- The logs record no manifest hash, so the manifest does not depend on itself.

## 4. Calibration verification sequence (procedure requirement)
4.1 The calibration script v1.5 takes two arguments only: MANIFEST and OUTDIR. It does not accept the pin arguments, and it is not pin-aware.
4.2 A calibration result may be accepted, or carried into any freeze, only if all of the following hold, in order:
    (a) the calibration script produced the outputs from the manifest under review;
    (b) the independent verifier CALIBRATION_VERIFY_v1.9.py was run on the same manifest and output directory, with the production pins in section 2;
    (c) all three of CONSTANTS_AGREE, RESIDUALS_AGREE and ELIGIBLE_SET_AGREE report PASS;
    (d) the verifier's output is retained with the run.
4.3 This sequence is enforced by procedure, not by code. The director may require code enforcement in a later candidate.
4.4 Sequencing of D3 (open programme decision; the director chooses one option and records it):
    Option A: fix D3 now, prospectively, with a justification that does not use development or held-out Delta. This is consistent with the research programme's requirement that the criteria are frozen in G1 before G2. The justification must be recorded.
    Option B: defer D3 until the development dispersion is available. The dispersion needs development predictions P_D and P_F, which are produced only under G2, from development classes alone. D3 would then be fixed before any held-out prediction is generated. This departs from the programme's order of freezing the criteria before G2, and the departure must be recorded as a deliberate change.
    D4 (d_min) is a standardised threshold. It does not depend on the scale of Delta, so it does not need the dispersion estimate. D5 can be decided now.

## 5. Criteria fields (from SUCCESS_NULL_CRITERIA_v1.2)
5.1 Observation unit: one record per conjugacy class; 247 development classes (the class list holds their observations, O_full_development, but no predictions); 268 held-out canonical classes, of which 245 are VERIFIED and form the primary population, including all 8 real characters.
5.2 Stratum rule: eight conductor strata, each casting one of eight equal votes (12.5 percent). Verified counts 13 (6), 39 (6), 65 (17), 91 (26), 195 (16), 273 (27), 455 (72), 1365 (75). The two largest strata hold 60 percent of verified classes and cast 25 percent of votes.
5.3 Weighting: equal weight per VERIFIED class (protocol v5). Closed.
5.4 Effect thresholds (director; both must be greater than zero; see section 4.4 for D3):
    delta_abs (absolute, squared log-error units): ____________
    d_min (standardised effect d = M / s): ____________
    D5 joint requirement: ____________
5.5 Standard deviation: sample standard deviation of Delta over the VERIFIED classes, divisor n - 1. If s = 0, d is undefined and the outcome is U.
5.6 Covariance diagnostics: var(Delta), var(e_D), var(e_F), cov(e_D, e_F), divisor n - 1, reported with every result.
5.7 Outcome categories (exhaustive and disjoint): A, F better by a meaningful margin; B, F better on average but below the margin; P, practically comparable, a practical-indifference band that is not an equivalence test; C, F worse by a meaningful margin; D, F not better and not worse by margin; U, undetermined.
5.8 Null and negative interpretation: as fixed in SUCCESS_NULL_CRITERIA_v1.2 section 8. A result concerns the tested construction, the H = 150 height and H_eff rule, the statistic and the verified population. It is not a proof that zero phases contain no predictive information generally.

## 6. Procedure (each step recorded; only after section 0 is cleared)
1. Independent recomputation of the candidate manifest hash, over the archive extracted into a fresh directory: name __________ UTC __________ value __________________________________________________________________
2. Code review of the artefacts in section 0: reviewer __________ UTC __________
3. Expected hashes for the freeze command, from the reviewed record: freeze tool ____________________________________________ verifier ____________________________________________
4. Verification record: python3 G1_VERIFY_MANIFEST_v7.py MANIFEST PACKAGE_DIR --record RECORD.json. Expected: RESULT: PASS, 21 entries.
5. Freeze: python3 G1_FREEZE_v7.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR --expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH
6. Full SHA-256 of FREEZE_RECORD.json at freeze time: __________________________________________________________________

## 7. Hashing, serialisation and limitations
- SHA-256 over exact bytes, 64 lower-case hexadecimal characters. Abbreviations are not valid.
- Canonical manifest serialisation: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
- The freeze tool reads the manifest by pathname after verification and refuses unless the bytes read match the hash verified earlier. A path swap therefore cannot substitute different content and pass that gate. The residual limitation is one of provenance (who placed the directory), not content integrity, unless a metadata value such as size or modification time influences a decision. No metadata influences the freeze decision.
- The freeze binds the snapshot and the record. The original directory should be made read-only or separated after freezing. A hard link is indistinguishable from a regular file by name; the hash binds content, not the link.

## 8. Approvals (full name, role, UTC timestamp, decision, own signature or authenticated identifier)
- (a) Criteria completed: D3, D4 and D5 recorded (with the option chosen under section 4.4), and the completed document's SHA-256 entered: __________
- (b) Countersignature of addendum revision 8: __________
- (c) Code review and approval of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py: __________
- (d) Code review and approval of CALIBRATION_VERIFY_v1.9.py: __________
- (e) Approval of G1 verifier v7, freeze tool v7 and tests v7, and review of both logs: __________
- (f) Freeze of the G1 package, identified by the step 1 SHA-256: __________

## 9. G2 authorisation (separate; not implied by any entry above)
- G2, the 247-class development verification: __________
- Conditions at G2 start: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; 13|6 self-test at H = 150 passes exactly; the production pins in section 2; the sequence in section 4.2 applied to any calibration result; eligibility, exclusions and readiness report produced before any numerical field is parsed; a readiness stop remains a stop.

## 10. Not covered
- Held-out Delta, the outcome categories and the success or null results are not computed and are not part of this record.
- Tests are controls and synthetic evidence. They are not a proof that every malformed input or filesystem race is handled.
- No calibration constants, residuals, development predictions or held-out predictions exist.
- FINAL_CHECKS_v1.5 is packaged as a hashed artefact. It was run in the sandbox, not from a fresh extraction, because it references a superseded calibration script (v1.3) that is not in the package.
