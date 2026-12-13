# G1 FREEZE RECORD, TEMPLATE VERSION 7 (UNSIGNED; NOT FROZEN; NOT FREEZABLE YET; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE_v6.md (retained unchanged). Nothing here is a signature, approval or freeze until completed and signed by the named people.

## 0. Blocking conditions
- Success and null criteria v1.2 (SUCCESS_NULL_CRITERIA_v1.2.md, sha256 2d6cf5032eb70214117ff665ea107c6660e29875ca873a9ce95bcdbd70240048): D3, D4 and D5 are OPEN. Completing them changes the package and requires a new candidate manifest. D1, D2 and D6 are closed by protocol v5.
- Code review of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py and CALIBRATION_VERIFY_v1.8.py: not completed.
- Review of G1_VERIFY_MANIFEST_v6.py, G1_FREEZE_v6.py, G1_VERIFY_TESTS_v6.py and the two logs: not completed.
- Addendum revision 7 (sha256 0334e4ad6bfd87738d722e7a1aa6f9d8052b568401dcb8050f560cb4e19e8a89): not countersigned.

## 1. Candidate, archive and tools (full SHA-256)
- Candidate manifest v6: G1_FREEZE_CANDIDATE_MANIFEST_v6.json, exact-bytes SHA-256 930235600288d4882a613de980afbdec59f7cf626c888df1739fbbc1e7241137 (proposed; to be recomputed independently; 21 entries)
- Single-file archive, manifest at top level and 21 entries under package/: G1_PACKAGE_REVIEW_v6.tar, SHA-256 b8ed617af8ee4701f4c22af07035a54db75e900d73b185b3f6e910d4c4665826
- Candidate verification record: G1_CANDIDATE_V6_VERIFICATION_RECORD.json, SHA-256 e3b54ef625030e824ae2002ed55c468111645184e23ac4d26ea93e52a946dfea
- Verifier v6: G1_VERIFY_MANIFEST_v6.py, SHA-256 ce09f4eb12bfda17dd7e910d15e1bf053f1b05199c84c290def2f1245cb1cc4d
- Freeze tool v6: G1_FREEZE_v6.py, SHA-256 d5445374b404dbc186535051bcf702456bedc525c076241d476eb4cb396a2d80
- Tests v6: G1_VERIFY_TESTS_v6.py, SHA-256 30c4a4350159fb3ebd0e79d2da88612cf32a54444ceb10a7bb857118a7898d66; log G1_VERIFY_TESTS_v6.json, SHA-256 38a6dc5f7049a47ce9ab0310b051852e0e3c6ec0e627ececabe4088475278d03 (39 of 39)
- Calibration verifier v1.8, SHA-256 8e9b97d39c63b74348fb53bfe0bc02181012d0b5975cee9eadd58f1c3473614b; harness v1.8, SHA-256 42d7a462771f1e6fefc7ccf8104344816f9764c18abcf35969c71b26bf6fa109; harness log, SHA-256 cf82dbb4c3ffab03f799bb2636f16e23522ff39d2ce67d468843aff61f922afa (271 of 271)

## 2. Integrity chain for the two logs (bootstrap distinguished from the final chain)
- Bootstrap run: a pre-release archive of the same tools was extracted into a fresh directory, and the calibration harness and the G1 suite were run there. Their logs record the hashes of the tools they tested. This is a documented, one-time generating step.
- Final chain: the two logs are entries of the final manifest, with their own SHA-256. The extracted package checks that each log's recorded tool hashes equal the hashes of the packaged tools. The bootstrap run is not treated as exempt: the bytes it produced are the bytes verified by the final manifest.
- The logs do not record the manifest hash, so the manifest does not depend on itself.

## 3. Criteria fields (from SUCCESS_NULL_CRITERIA_v1.2)
3.1 Observation unit: one record per conjugacy class; 247 development classes; 268 held-out canonical classes, of which 245 are VERIFIED and form the primary population, including all 8 real characters.
3.2 Stratum rule: eight conductor strata; each casts one of eight equal votes (12.5 percent) regardless of size. Verified counts 13 (6), 39 (6), 65 (17), 91 (26), 195 (16), 273 (27), 455 (72), 1365 (75). The two largest strata hold 60 percent of verified classes and cast 25 percent of votes.
3.3 Weighting: equal weight per VERIFIED class (protocol v5). Closed.
3.4 Effect thresholds (director; all must be greater than zero):
    delta_abs (absolute, squared log-error units): ____________
    d_min (standardised effect d = M / s): ____________
    D5 joint requirement (A requires both thresholds unless recorded otherwise): ____________
3.5 Standard deviation: sample standard deviation of Delta over the VERIFIED classes, divisor n - 1. If s = 0, d is undefined and the outcome is U.
3.6 Covariance diagnostics: var(Delta), var(e_D), var(e_F), cov(e_D, e_F), divisor n - 1, reported with every result.
3.7 Outcome categories (exhaustive and disjoint): A, F better by a meaningful margin; B, F better on average but below the margin; P, practically comparable, a practical-indifference band that is not an equivalence test; C, F worse by a meaningful margin; D, F not better and not worse by margin; U, undetermined.
3.8 Null and negative interpretation: as fixed in SUCCESS_NULL_CRITERIA_v1.2 section 8. A result concerns the tested construction, the H = 150 height and H_eff rule, the statistic and the verified population. It is not a proof that zero phases contain no predictive information generally.

## 4. Procedure (each step recorded; only after section 0 is cleared)
1. Independent recomputation of the candidate manifest hash, over the archive extracted into a fresh directory: name __________ UTC __________ value __________________________________________________________________
2. Code review of the artefacts in section 0: reviewer __________ UTC __________
3. Expected hashes for the freeze command, from the reviewed record: freeze tool ____________________________________________ verifier ____________________________________________
4. Verification record: python3 G1_VERIFY_MANIFEST_v6.py MANIFEST PACKAGE_DIR --record RECORD.json. Expected: RESULT: PASS, 21 entries.
5. Freeze: python3 G1_FREEZE_v6.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR --expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH
6. Full SHA-256 of FREEZE_RECORD.json at freeze time: __________________________________________________________________

## 5. Hashing, serialisation and limitations
- SHA-256 over exact bytes, 64 lower-case hexadecimal characters. Abbreviations are not valid.
- Canonical manifest serialisation: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
- The freeze tool reads the manifest by pathname after verification, and it refuses unless the bytes read match the hash verified earlier. A path swap therefore cannot substitute different content and pass that gate. The residual limitation concerns provenance: who placed the directory. It is not a content-integrity race, unless a metadata value such as size or modification time influences a decision. No metadata influences the freeze decision.
- The freeze binds the snapshot and the record. The original directory should be made read-only or separated after freezing. A hard link is indistinguishable from a regular file by name; the hash binds content, not the link.

## 6. Approvals (full name, role, UTC timestamp, decision, own signature or authenticated identifier)
- (a) Criteria completed: D3, D4 and D5 recorded, and the completed document's SHA-256 entered: __________
- (b) Countersignature of addendum revision 7: __________
- (c) Code review and approval of calibration script v1.5: __________
- (d) Code review and approval of calibration verifier v1.8 (v1.7 and earlier superseded for population reconciliation): __________
- (e) Approval of verifier v6, freeze tool v6 and tests v6, and review of both logs: __________
- (f) Freeze of the G1 package, identified by the step 1 SHA-256: __________

## 7. G2 authorisation (separate; not implied by any entry above)
- G2, the 247-class development verification: __________
- Conditions at G2 start: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; 13|6 self-test at H = 150 passes exactly; eligibility, exclusions and readiness report produced before any numerical field is parsed; a readiness stop remains a stop.

## 8. Not covered
- Held-out Delta, the outcome categories and the success or null results are not computed and are not part of this record.
- Tests are controls and synthetic evidence. They are not a proof that every malformed input or filesystem race is handled.
- No calibration constants, residuals or held-out predictions exist.
- FINAL_CHECKS_v1.5 is packaged as a hashed artefact. It was run in the sandbox, not from a fresh extraction, because it references a superseded calibration script (v1.3) that is not in the package.
