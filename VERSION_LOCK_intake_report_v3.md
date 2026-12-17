# REPORTING VERSION LOCK: intake_check_v3 and make_final_report_v3 (for the returned local run)

Status: reporting version lock. NOT a G1 or G2 freeze; adopts no governance decision; changes no verification rule.

Locked: intake_check_v3.py, SHA-256 0079ea698481b52d6db2c31006108688526e0a649198850700037c6c8348c7a1; make_final_report_v3.py, SHA-256 18549f4964c2257c959f397be25a09d6f66bf2bb884329fd411bf6c3eec89ac4.
History retained: v1 and v2 of both tools, in INTAKE/history/.

Tested (all as expected):
- Production intake on the 30-record checkpoint: INCOMPLETE, exit 2; sidecar matches the output.
- Provisional report generated under a non-TEST name; overwrite refused.
- Intake JSON edited after the run: report refused (sidecar mismatch).
- Intake state set to COMPLETE with pending classes, sidecar regenerated: report refused (state inconsistent with checks and counts).
- Production intake with a non-pinned canonical manifest: refused.
- Test-mode complete run: report with a non-TEST name refused; report with TEST in its name accepted and titled TEST ONLY.
- Tampered test-mode run: intake exit 1; report refused; no file written.

Limit: the production complete path has not yet been exercised on a 247-record return. The first return will be its first real test.
