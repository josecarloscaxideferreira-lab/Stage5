# REPORTING VERSION LOCK: reconcile_247_v4 (for the local sequential run)

Status: a reporting version lock. It is NOT a G1 or G2 freeze, it adopts no governance decision, and it changes no verification rule.

Locked version: reconcile_247_v4.py, SHA-256 42dbb0be324759b6d228451d83a528d50ddee5ab14920d4e141c1974a879b951.
Earlier versions retained as history: reconcile_247_v1.py, v2, v3 (v3 SHA-256 573b80dcbc55eb93790dd1c33b949c34c9382e5eb158d7d37c3ecef309ef26db).
Why v4 rather than v3: the requested behaviour changes exit status for a complete run, so v4 is the version to use.

Controls run on v4 (all as expected):
- Real incomplete state, summary removed: exit 2, INCOMPLETE, all checks pass.
- Complete run (synthetic, first 30 positions), summary and final manifest present: exit 0, COMPLETE.
- Complete run, summary missing: exit 1 (check 6 fails).
- Complete run, final manifest missing: exit 1 (check 10 fails).
- Complete run, one manifest hash tampered: exit 1 (check 10 fails).

Claims kept separate in every output:
- Record integrity: checks 2, 5, 9, 10.
- Classification consistency: checks 1, 3, 4, 6, 7, 8.
- Numerical verification: performed by the runner. Not re-performed by this script.

Limits: the synthetic complete run tests the logic, not a finished run. The real state is INCOMPLETE. Check 7 mirrors the runner's rule, so it establishes internal consistency, not numerical correctness.
