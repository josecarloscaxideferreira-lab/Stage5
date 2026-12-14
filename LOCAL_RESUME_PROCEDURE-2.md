# LOCAL RESUME PROCEDURE (sequential, resumable; resumes at position 31)

1. Unpack DEV_RUNNER_PACKAGE_v1.tar.gz. Confirm the runner SHA-256 b5d53c15ec9fefdb1e4da17cedcd90e35d50f32d4f9e25952db9982ec69fc98b.
2. Place the 30 canonical records in records/. Copy RECORDS_SHA256_30.txt into the package root and check from the package root: sha256sum -c RECORDS_SHA256_30.txt. All 30 lines must pass.
3. Before running: confirm 30 records present; SUMMARY expected 28 VERIFIED, 2 NOT VERIFIED, 217 pending.
4. Run sequentially with no time budget, logging everything:
   python3 dev_verify_run.py 1000000 > LOGS/run_$(date -u +%Y%m%dT%H%M%SZ).log 2>&1; echo "exit $?"
   The runner skips recorded classes and resumes at position 31.
5. Summarise: python3 summarise_records.py > LOGS/summary.log 2>&1
6. Consistency: python3 REPORTING/breakdown_records_v3.py > LOGS/consistency.log 2>&1 (expects passed: True).
7. Final accounting must reconcile: VERIFIED + NOT VERIFIED = completed; completed + pending = 247. A class interrupted by a crash is pending, not failed.
8. Keep the two NOT VERIFIED records (1155|1.1.1.5, 1155|1.1.2.5) unchanged.

Verification rule: unchanged. This procedure involves development zero verification only.

9a. Final manifest, required for a complete run, created after the last record is written:
    cd DEV_RUNNER_PACKAGE_v1 && sha256sum records/*.json > RECORDS_SHA256_FINAL.txt && cd ..
    Then run step 9. A complete run without this manifest, or with a missing summary, exits 1.

9. Reconcile (exit 0 = complete and all checks pass; exit 2 = incomplete, checks pass so far; exit 1 = a check failed):
   Keep the layout: DEV_RUNNER_PACKAGE_v1/, LOGS/ and REPORTING/ side by side in one folder, with reconcile_247_v4.py in REPORTING/.
   From that folder: python3 REPORTING/reconcile_247_v4.py ; the output is REPORTING/RECONCILIATION_v4_current.json. Exit 0 complete (all checks pass, summary and final manifest present); exit 2 incomplete with checks passing; exit 1 a check failed.
10. Return to the project: the records/ folder, SUMMARY.json, the run logs, LOGS/ATTEMPTS_LOG.md and RECONCILIATION_v4_current.json.
