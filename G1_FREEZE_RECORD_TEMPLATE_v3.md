# G1 FREEZE RECORD, TEMPLATE VERSION 3 (UNSIGNED; NOT FROZEN; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE_v2.md (retained unchanged; sha256 093e3985928002a18917245e844562096379c167239153e1e4e5c8f08ce7b751).
Nothing in this template is a signature, an approval or a freeze until completed and signed by the named people.

## 1. Candidate
- Candidate manifest: G1_FREEZE_CANDIDATE_MANIFEST.json, exact-bytes SHA-256 9ff61255ba70d0d237250b099237330f8afdc456f73f82bf6ddfd0d81f58ae10 (proposed; to be recomputed independently)
- Candidate verification record (exact-directory run in a dedicated package directory): G1_CANDIDATE_VERIFICATION_RECORD.json, sha256 67ff9fb221e6072cf0bc314221fa411ee124aa0b86c16521cc65b1dd0947dc80
- Verifier: G1_VERIFY_MANIFEST_v2.py, sha256 cea59ed15c8c43f1fb040e9d8847aa0c7762df335bfd09efed6e9a6fd26811a2
- Freeze tool: G1_FREEZE.py, sha256 3989077b96b8633c5428f6958d0b8faa7d9a06b47d512e6020e17b635f25733b
- Verifier tests: G1_VERIFY_TESTS.py, sha256 6faccf425210db9ed53e3f76820224947960f28719aa6f83334e8b80d7c32f17; log G1_VERIFY_TESTS.json, sha256 9f5812e25492efae4c58aef8a186a7e92f0d7e586273773a26387ef1f14a0d4f (35 of 35 cases)

## 2. Procedure (in this order; each step is recorded)
1. Independent recomputation of the candidate manifest hash (full SHA-256) by a named reviewer, using a dedicated package directory that holds exactly the listed files and the manifest: __________ (name), __________ (UTC).
2. Verification record: python3 G1_VERIFY_MANIFEST_v2.py MANIFEST PACKAGE_DIR --record RECORD.json (exact mode; no --allow-extra). Expected: RESULT: PASS, 29 entries.
3. Freeze: python3 G1_FREEZE.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR. The tool re-verifies the package, refuses on any change since step 2, hashes and snapshots the same bytes, and writes FREEZE_RECORD.json with the full governance-log SHA-256 at freeze time.
4. Record the freeze-time SHA-256 of FREEZE_RECORD.json: __________________________________________________ (full, 64 characters)

## 3. Hashing and serialisation (applies to every hash in this record)
- SHA-256 over exact file bytes, written as 64 lower-case hexadecimal characters. Abbreviations are not valid.
- Canonical manifest serialisation: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
- Residual limits, stated: the freeze binds the snapshot and the record, not the original package directory after freezing. Make the package directory read-only, or keep it separate, after freezing. Hard links are indistinguishable from regular files by name; the hash binds the content, not the link.

## 4. Approvals (each: full name, role, UTC timestamp, decision, own signature or authenticated identifier)
- (a) Countersignature of addendum revision 3 (STAGE6_CALIBRATION_ADDENDUM_v1.4_FOR_COUNTERSIGNATURE.md; sha256 51d3e0a8438fecaa8e15c32b9d139cb67e498dccf05231775a7375bd9c5c70e5): Name ________ Role ________ UTC ________ Decision ________ Signature ________
- (b) Code review and approval of CALIBRATION_CONSTANTS_SCRIPT_v1.4.py (full SHA-256 to be entered from the manifest): Name ________ Role ________ UTC ________ Decision ________ Signature ________
- (c) Code review and approval of CALIBRATION_VERIFY_v1.4.py: Name ________ Role ________ UTC ________ Decision ________ Signature ________
- (d) Review and approval of the verifier, freeze tool and tests (G1_VERIFY_MANIFEST_v2.py, G1_FREEZE.py, G1_VERIFY_TESTS.py): Name ________ Role ________ UTC ________ Decision ________ Signature ________
- (e) Confirmation that v1.2 and v1.3 artifacts are unchanged and superseded: Name ________ Role ________ UTC ________ Decision ________ Signature ________
- (f) Decision on whether the verification and freeze tooling belongs in the frozen set. If yes, a new candidate manifest must be produced and verified before this record is completed: Name ________ Role ________ UTC ________ Decision ________ Signature ________
- (g) Freeze of the G1 package, identified by the step 4 SHA-256: Name ________ Role ________ UTC ________ Decision ________ Signature ________

## 5. G2 authorisation (separate; not implied by any entry above)
- G2, the 247-class development verification: Name ________ Role ________ UTC ________ Decision ________ Signature ________
- Conditions at G2 start: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; 13|6 self-test at H = 150 passes exactly; eligibility, exclusions and readiness report produced before any calibration step; a readiness stop remains a stop.

## 6. Not covered by this record
- The implementation has been tested (synthetic and negative controls) but has not been independently code-reviewed, and this record does not claim that it has.
- The verifier and tests cover the listed controls. They are not a proof that every malformed manifest or filesystem edge case is handled.
- Held-out and development data are not part of the frozen set and are not verified by it.
- No calibration constants, residuals or held-out predictions exist.
