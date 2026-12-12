# G1 FREEZE RECORD, TEMPLATE VERSION 5 (UNSIGNED; NOT FROZEN; NOT FREEZABLE YET; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE_v4.md (retained unchanged). Nothing here is a signature, approval or freeze until completed and signed by the named people.

## 0. Blocking conditions before any freeze
- The success and null criteria are not complete. SUCCESS_NULL_CRITERIA_v1.0.md (sha256 567cbc4716d683de88814ccae7631321c3f671a5745b8c5fe80644915cd1fda7) still has director decisions D1 to D6 open. Completing them changes that file, which changes this package, so a new candidate manifest is then required. This candidate v3 cannot be frozen as it stands.
- Code review of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py, CALIBRATION_VERIFY_v1.6.py, G1_VERIFY_MANIFEST_v4.py and G1_FREEZE_v3.py has not been completed.
- Addendum revision 5 (sha256 eae261e50e10bdf763909f7528efffb49811fe9e11a6b45d04e15a8116392bb8) has not been countersigned.

## 1. Candidate, archive and tools (full SHA-256)
- Candidate manifest v3: G1_FREEZE_CANDIDATE_MANIFEST_v3.json, exact-bytes SHA-256 29ab9bb84bfd4df945245229b9bcdb7d83a725c5a6062a776e0b7876cbb0e404 (PROPOSED; to be recomputed independently; 20 entries)
- Single-file archive of the exact package: G1_PACKAGE_REVIEW_v3.tar, SHA-256 c8d889dcc947b3a5df37975e938b3fa124e79370569022bdb8205d2c69fdb092 (contains the 20 entries and the manifest, flat, no other files)
- Candidate verification record: G1_CANDIDATE_V3_VERIFICATION_RECORD.json, SHA-256 ae03298f4995fb1b3e8a3535ff0ecbc3ab99df65fb44e2b1e2fcde94afbd3d16
- Verifier v4: G1_VERIFY_MANIFEST_v4.py, SHA-256 726f8f448b52b52871aafad1e6c9389e3b4ce9cb55e62c3da64372af8c0eecbc
- Freeze tool v3: G1_FREEZE_v3.py, SHA-256 764ee45a64a30ee5c2501b14aaac3ae519f3714f0683d98b3813cfdc6dbbcce3
- Tests v3: G1_VERIFY_TESTS_v3.py, SHA-256 9e7f8528891fae9e92765e07f0d7164752f43472c9d40ad4d812284f6f09cd40; log G1_VERIFY_TESTS_v3.json, SHA-256 ed67e8ef62b20b1ac7a6c198f7d132b7f704055d4bd479430b7ee48f7dc0352c (39 of 39; excluded from the manifest)
- Known cosmetic defect: the test runner prints "verifier v3 and freeze v2" in its summary line. The tests exercise verifier v4 and freeze v3. This is a message string only and is not fixed in this package, to keep the manifest unchanged.

## 2. Procedure (each step recorded; run only after section 0 is cleared)
1. Independent recomputation of the candidate manifest hash, over the archive extracted into a fresh directory: name __________ UTC __________ value __________________________________________________________________
2. Code review of the four code artefacts in section 0: reviewer __________ UTC __________
3. Expected hashes for the freeze command, from the reviewed record: freeze tool ____________________________________________ verifier ____________________________________________
4. Verification record: python3 G1_VERIFY_MANIFEST_v4.py MANIFEST PACKAGE_DIR --record RECORD.json. Expected RESULT: PASS, 20 entries.
5. Freeze: python3 G1_FREEZE_v3.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR --expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH
6. Full SHA-256 of FREEZE_RECORD.json at freeze time: __________________________________________________________________

## 3. Hashing, serialisation and residual limits
- SHA-256 over exact bytes, 64 lower-case hexadecimal characters. Abbreviations are not valid.
- Canonical manifest serialisation: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
- The verifier opens the manifest and every listed file through descriptors with O_NOFOLLOW. This narrows, but does not eliminate, operating-system-level races outside the process.
- The freeze binds the snapshot and the record, not the original directory after freezing. Make that directory read-only or separate it after freezing. A hard link is indistinguishable from a regular file by name; the hash binds content, not the link.

## 4. Approvals (full name, role, UTC timestamp, decision, own signature or authenticated identifier)
- (a) Success and null criteria completed, decisions D1 to D6 recorded, and the completed document's SHA-256 entered: __________
- (b) Countersignature of addendum revision 5 (sha256 eae261e50e10bdf763909f7528efffb49811fe9e11a6b45d04e15a8116392bb8): __________
- (c) Code review and approval of calibration script v1.5: __________
- (d) Code review and approval of verifier v1.6: __________
- (e) Approval of G1 verifier v4, freeze tool v3 and tests v3: __________
- (f) Freeze of the G1 package, identified by the step 1 SHA-256: __________

## 5. G2 authorisation (separate; not implied by any entry above)
- G2, the 247-class development verification: __________
- Conditions at G2 start: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; 13|6 self-test at H = 150 passes exactly; eligibility, exclusions and readiness report produced before any numerical field is parsed; a readiness stop remains a stop.

## 6. Not covered
- The held-out Delta and the success and null categories are not computed and are not part of this record.
- Tests are controls and synthetic evidence; they are not a proof that every malformed input or filesystem race is handled.
- No calibration constants, residuals or held-out predictions exist.
