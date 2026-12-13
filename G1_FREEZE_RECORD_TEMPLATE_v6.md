# G1 FREEZE RECORD, TEMPLATE VERSION 6 (UNSIGNED; NOT FROZEN; NOT FREEZABLE YET; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE_v5.md (retained unchanged). Nothing here is a signature, approval or freeze until completed and signed by the named people.

## 0. Blocking conditions
- Success and null criteria v1.1 (SUCCESS_NULL_CRITERIA_v1.1.md, sha256 57af9dbce856f56ac7bb1dfc0fc770450e472b1badfdc9cb8e74517401a0caf9): decisions D3 (delta_abs), D4 (d_min) and D5 (joint or single threshold) are OPEN. Completing them changes the package and requires a new candidate manifest. D1, D2 and D6 are closed by protocol v5.
- Code review of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py and CALIBRATION_VERIFY_v1.7.py: not completed.
- Code review of G1_VERIFY_MANIFEST_v5.py and G1_FREEZE_v5.py: not completed.
- Addendum revision 6 (sha256 97614162f41c89203008c4efe966454b29672ccb8c335b5b35e395969e8e8786): not countersigned.
- Failed candidate v4 is superseded. Do not use it.

## 1. Candidate, archive and tools (full SHA-256)
- Candidate manifest v5: G1_FREEZE_CANDIDATE_MANIFEST_v5.json, exact-bytes SHA-256 a3f283d922e565babcb9fc1e72b5f1076a466b85333b0da03dcd549136afb888 (proposed; to be recomputed independently; 21 entries)
- Single-file archive, manifest at top level and 21 entries under package/: G1_PACKAGE_REVIEW_v5.tar, SHA-256 879afd80e24249d3ffb8e5ee232a37c82a7c161df314ee5ac5107f02cfb99cc7
- Candidate verification record: G1_CANDIDATE_V5_VERIFICATION_RECORD.json, SHA-256 d548c0e0d33e8462a73edf0f3c39a3e59ef925398959d9a2b9fc6d1c02b6d996
- Verifier v5: G1_VERIFY_MANIFEST_v5.py, SHA-256 2297767356f2fd0fd8a6392cb9e02c8aca2744e1313084dc074b57ed2b1de362
- Freeze tool v5: G1_FREEZE_v5.py, SHA-256 608e0cb82aa3e12ae0ec4b887fd35c636c9bbd4b6e1b7a2849d5d1c141d18c2b
- Tests v5: G1_VERIFY_TESTS_v5.py, SHA-256 8070693f7f69563e6577965b93c1233a5b6a988ced1d21628260d51c301d9cdb; log G1_VERIFY_TESTS_v5.json, SHA-256 2da89313f5d02e45dbcb05733b2f74810d9ea10c83ef4fcb41c1e129a81dd679 (39 of 39)
- Calibration verifier v1.7, SHA-256 dd013bf9179db0db786d83637882638e0defc8c919920778948511f7060c48d1; harness v1.7, SHA-256 97032cee2c74ddd5c96e68bd10c9c9ecc2f459b5a6cd7779ec504d6de39ae5c5; harness log, SHA-256 cbf5bf875560ce43cb63f3522b0be854b200265408531ee2372d64bba80f9118 (259 of 259 synthetic)

## 2. Criteria, to be completed and recorded before any freeze (fields from SUCCESS_NULL_CRITERIA_v1.1)
2.1 Observation unit: one record per conjugacy class. Development pool: 247 classes. Held-out population: 268 canonical classes, of which 245 are VERIFIED and form the primary population, including all 8 real characters. Each class counts once; conjugate pairs are not counted twice.
2.2 Stratum rule: eight conductor strata with verified counts 13 (6), 39 (6), 65 (17), 91 (26), 195 (16), 273 (27), 455 (72), 1365 (75). H1 counts strata unweighted, all eight vote, and no minimum size applies, all as fixed by protocol v5.
2.3 Weighting: equal weight per VERIFIED class (protocol v5). Closed.
2.4 Effect thresholds (director):
    delta_abs (absolute, squared log-error units; greater than zero): ____________
    d_min (standardised effect d = M / s; greater than zero): ____________
    D5 joint requirement (A requires both thresholds, unless recorded otherwise): ____________
2.5 Standard deviation: sample standard deviation of Delta over the VERIFIED classes, divisor n - 1. If s = 0, d is undefined and the outcome is U.
2.6 Covariance diagnostics, reported with every result: var(Delta), var(e_D), var(e_F), cov(e_D, e_F), divisor n - 1.
2.7 Outcome categories (exhaustive and disjoint): A, F better by a meaningful margin; B, F better on average but below the margin; P, practically comparable (|M| < delta_abs and |d| < d_min; a practical-indifference band, not equivalence); C, F worse by a meaningful margin; D, F not better and not worse by margin; U, undetermined.
2.8 Null and negative interpretation: fixed in SUCCESS_NULL_CRITERIA_v1.1 section 8. Any result concerns the tested construction, the H = 150 height and H_eff rule, the statistic and the verified population. It is not a proof that zero phases contain no predictive information generally.

## 3. Procedure (each step recorded; only after section 0 is cleared)
1. Independent recomputation of the candidate manifest hash, over the archive extracted into a fresh directory: name __________ UTC __________ value __________________________________________________________________
2. Code review of the four code artefacts in section 0: reviewer __________ UTC __________
3. Expected hashes for the freeze command, from the reviewed record: freeze tool ____________________________________________ verifier ____________________________________________
4. Verification record: python3 G1_VERIFY_MANIFEST_v5.py MANIFEST PACKAGE_DIR --record RECORD.json. Expected: RESULT: PASS, 21 entries.
5. Freeze: python3 G1_FREEZE_v5.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR --expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH
6. Full SHA-256 of FREEZE_RECORD.json at freeze time: __________________________________________________________________

## 4. Hashing, serialisation and residual limits
- SHA-256 over exact bytes, 64 lower-case hexadecimal characters. Abbreviations are not valid.
- Canonical manifest serialisation: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
- The verifier reads the manifest and every listed file through descriptors with O_NOFOLLOW. The freeze tool re-reads the manifest by path, after verification, and refuses unless the bytes match the verified hash. The trusted-parent-path assumption is stated: the directories above each listed file are assumed not to be replaced by the attacker during verification. This is documented as a residual limitation, not a full per-component walk for the manifest's parent path.
- The freeze binds the snapshot and the record, not the original directory after freezing. A hard link is indistinguishable from a regular file by name.

## 5. Approvals (full name, role, UTC timestamp, decision, own signature or authenticated identifier)
- (a) Criteria completed: D3, D4, D5 recorded and the completed document's SHA-256 entered: __________
- (b) Countersignature of addendum revision 6: __________
- (c) Code review and approval of calibration script v1.5: __________
- (d) Code review and approval of calibration verifier v1.7 (v1.6 and earlier superseded; v1.6 accepts NaN constants): __________
- (e) Approval of verifier v5, freeze tool v5 and tests v5: __________
- (f) Freeze of the G1 package, identified by the step 1 SHA-256: __________

## 6. G2 authorisation (separate; not implied by any entry above)
- G2, the 247-class development verification: __________
- Conditions at G2 start: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; 13|6 self-test at H = 150 passes exactly; eligibility, exclusions and readiness report produced before any numerical field is parsed; a readiness stop remains a stop.

## 7. Not covered
- Held-out Delta, the outcome categories and the success or null results are not computed and are not part of this record.
- Tests are controls and synthetic evidence. They are not a proof that every malformed input or filesystem race is handled.
- No calibration constants, residuals or held-out predictions exist.
