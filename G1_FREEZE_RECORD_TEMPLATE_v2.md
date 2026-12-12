# G1 FREEZE RECORD, TEMPLATE VERSION 2 (UNSIGNED; NOT FROZEN; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE.md (version 1, retained unchanged; sha256 38b11985323e8f568a9732911d7c4b595d8317082687835f29d087c614c7e869).
Nothing in this template is a signature, an approval or a freeze until completed and signed by the named people.

## 1. Proposed freeze identifier (unverified until independently recomputed)
- Candidate manifest: G1_FREEZE_CANDIDATE_MANIFEST.json
- Proposed freeze identifier, full SHA-256 over the exact bytes of that file: 9ff61255ba70d0d237250b099237330f8afdc456f73f82bf6ddfd0d81f58ae10
- Independent recomputation performed by (name, role): ______________________   UTC time: ____________
- Recomputed value: ____________________________________________________________ (must equal the proposed value, character for character)

## 2. Hashing and serialisation procedure (applies to every hash in this record)
- Hash: SHA-256 over the exact bytes of the file, written as 64 lower-case hexadecimal characters. Abbreviations are not valid in this record.
- Canonical serialisation of the manifest: json.dumps(obj, indent=1, sort_keys=True) followed by a single LF, UTF-8. A manifest that does not round-trip to its own bytes fails.
- Standalone verifier: G1_VERIFY_MANIFEST.py, sha256 bb0f6628131ee350be542503acfbd1314556b7f91c37d6697640404f53ca7fb4. Usage: python3 G1_VERIFY_MANIFEST.py G1_FREEZE_CANDIDATE_MANIFEST.json <directory containing the 29 listed files>. Expected output on the candidate: RESULT: PASS, 29 entries.
- Paths in the manifest are relative to the GOVERNANCE directory.

## 3. Governance log at freeze
- SHA-256 of GOVERNANCE_LOG.md (exact bytes) at the moment of freeze: ____________________________________________________________
- UTC time of that hash: ____________
- The log is append-only and sits outside the frozen set. Its freeze-time hash is recorded here, not inside the manifest.

## 4. Approvals (each: full name, role, UTC timestamp, decision, and the person's own signature or authenticated identifier)
- (a) Countersignature of addendum revision 3 (STAGE6_CALIBRATION_ADDENDUM_v1.4_FOR_COUNTERSIGNATURE.md; SHA-256 51d3e0a8438fecaa8e15c32b9d139cb67e498dccf05231775a7375bd9c5c70e5): Name __________ Role __________ UTC __________ Decision (approve / return) __________ Signature __________
- (b) Approval of CALIBRATION_CONSTANTS_SCRIPT_v1.4.py after code review (full SHA-256 to be entered from the manifest): Name __________ Role __________ UTC __________ Decision __________ Signature __________
- (c) Approval of CALIBRATION_VERIFY_v1.4.py after code review: Name __________ Role __________ UTC __________ Decision __________ Signature __________
- (d) Confirmation that the v1.2 and v1.3 artifacts are unchanged and superseded, as recorded in their superseded notes: Name __________ Role __________ UTC __________ Decision __________ Signature __________
- (e) Freeze of the G1 package, identified by the freeze identifier in section 1: Name __________ Role __________ UTC __________ Decision __________ Signature __________

## 5. Separate G2 authorisation (not implied by any entry above)
- G2, the 247-class development verification: Name __________ Role __________ UTC __________ Decision __________ Signature __________
- Conditions to be confirmed at G2 start: fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record written; 13|6 self-test at H = 150 passes exactly; eligibility, exclusions and readiness report produced before any calibration step; a readiness stop remains a stop.

## 6. Not covered by this record
- The implementation has been checked by its test harness and by its readiness-logic evidence. It has not been independently code-reviewed, and this record does not claim that it has.
- The held-out and development data are not part of the frozen set and are not verified by it.
- No calibration constants, residuals or held-out predictions exist as of this template.
