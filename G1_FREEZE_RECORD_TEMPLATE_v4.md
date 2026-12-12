# G1 FREEZE RECORD, TEMPLATE VERSION 4 (UNSIGNED; NOT FROZEN; G2 NOT AUTHORISED)
Supersedes G1_FREEZE_RECORD_TEMPLATE_v3.md (retained unchanged; sha256 86d9727b7a06bb77b293f67a9f8a3e510a4e458f98dfcfc258d140cc9abb6fd9).
Nothing in this template is a signature, an approval or a freeze until completed and signed by the named people.

## 1. Candidate and tools (full SHA-256)
- Candidate manifest v2: G1_FREEZE_CANDIDATE_MANIFEST_v2.json, exact-bytes SHA-256 b5c4398427782dc8431da30208608238da3ad7c232c5d67a6b0e408a68f994bc (PROPOSED; to be recomputed independently)
- Candidate verification record (exact-directory run in a dedicated package directory): G1_CANDIDATE_V2_VERIFICATION_RECORD.json, sha256 a50a100f222a42288f1399043c217e940df2b70bd7b6016cf4d7815bf48705a2
- Verifier v3: G1_VERIFY_MANIFEST_v3.py, sha256 7737db4d3fa6ff443173bd4911d0b909c74cf71088a9291da519c31a79a9c127
- Freeze tool v2: G1_FREEZE_v2.py, sha256 0ca0452f903be2d7cc2b70a3c486f77edc7e26abb28935f5f28470da4df409cc
- Tests v2: G1_VERIFY_TESTS_v2.py, sha256 b18cb8bafd8858e55f5a13fcdc06f052ed1172a6ee053b9c5d8bd22e75786e48; test log G1_VERIFY_TESTS_v2.json (39 of 39 at the time of drafting; excluded from the manifest)

## 2. Procedure (each step is recorded)
1. Independent recomputation of the candidate manifest hash by a named reviewer, over a dedicated package directory holding exactly the 19 listed files and the manifest: name __________ UTC __________ recomputed value __________________________________________________________________
2. Code review of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py, CALIBRATION_VERIFY_v1.5.py, G1_VERIFY_MANIFEST_v3.py and G1_FREEZE_v2.py: reviewer __________ UTC __________
3. Expected hashes for the freeze command, taken from the reviewed record: freeze tool __________________________________________________________________ verifier __________________________________________________________________
4. Verification record: python3 G1_VERIFY_MANIFEST_v3.py MANIFEST PACKAGE_DIR --record RECORD.json (exact mode). Expected: RESULT: PASS, 19 entries.
5. Freeze: python3 G1_FREEZE_v2.py MANIFEST PACKAGE_DIR RECORD GOVERNANCE_LOG OUTDIR --expected-freeze-tool-sha256 HASH --expected-verifier-sha256 HASH
6. Full SHA-256 of FREEZE_RECORD.json at freeze time: __________________________________________________________________ (64 characters)

## 3. Hashing and serialisation
- SHA-256 over exact file bytes, 64 lower-case hexadecimal characters. Abbreviations are not valid.
- Canonical manifest serialisation: json.dumps(obj, indent=1, sort_keys=True) + LF, UTF-8.
- Residual limits: the freeze binds the snapshot and the record, not the original package directory after freezing. Make that directory read-only or separate it after freezing. A hard link is indistinguishable from a regular file by name; the hash binds content, not the link.
- The verifier walks from a directory descriptor with O_NOFOLLOW at each component. This narrows, but does not eliminate, the operating-system-level races that remain outside the process.

## 4. Approvals (full name, role, UTC timestamp, decision, own signature or authenticated identifier)
- (a) Countersignature of addendum v1.4, revision 4 (STAGE6_CALIBRATION_ADDENDUM_v1.4_FOR_COUNTERSIGNATURE.md, sha256 5ad8d3625981c8bff72b257f0d9932e06b1f30bd8250bac7b8abf44d076c22a9): __________
- (b) Approval of CALIBRATION_CONSTANTS_SCRIPT_v1.5.py after code review: __________
- (c) Approval of CALIBRATION_VERIFY_v1.5.py after code review: __________
- (d) Approval of verifier v3, freeze tool v2 and tests v2: __________
- (e) Confirmation that v1.4 calibration artefacts, revision 3 and earlier versions are retained unchanged and superseded, and that script v1.4 must not be used: __________
- (f) Freeze of the G1 package, identified by the step 1 SHA-256: __________

## 5. G2 authorisation (separate; not implied by any entry above)
- G2, the 247-class development verification: __________
- Conditions at G2 start: settings fingerprint 8ed588c2f41765097dded6d3f0cd85fb73ec132efb3cf29144b48be7a08916ae; environment record; 13|6 self-test at H = 150 passes exactly; eligibility, exclusions and readiness report produced before any numerical field is parsed; a readiness stop remains a stop.

## 6. Not covered
- Not independently code-reviewed or externally reproduced unless step 1 and step 2 are completed and recorded.
- The verification and freeze tooling has been tested with synthetic and negative controls. Those controls are not a proof that every malformed input or filesystem race is handled.
- Development and held-out data are not part of the frozen set.
- No calibration constants, residuals or held-out predictions exist.
