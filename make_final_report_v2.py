#!/usr/bin/env python3
# Final accounting report v2 (reporting only). Refuses any failed intake; labels the report by mode and state; binds it to
# the intake result. Usage: make_final_report_v2.py RETURN_DIR INTAKE_JSON OUTPUT.md
import datetime, hashlib, json, os, sys
RET, INTAKE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
def sha(p):
    with open(p,'rb') as f: return hashlib.sha256(f.read()).hexdigest()
rep=json.load(open(INTAKE))
if rep['state']=='CHECK FAILED':
    print('REFUSED: intake state is CHECK FAILED; no report is produced.'); sys.exit(1)
if rep.get('mode') not in ('PRODUCTION','TEST'):
    print('REFUSED: intake mode is not recognised.'); sys.exit(1)
c=rep['counts']; ch=rep['checks']; pv=rep['provenance']
if rep['mode']=='TEST': title='TEST ONLY: NOT A FINAL REPORT'
elif rep['state']=='COMPLETE': title='FINAL ACCOUNTING REPORT'
else: title='PROVISIONAL REPORT: INCOMPLETE RUN'
def ok(name): return 'PASS' if ch[name]['passed'] else 'FAIL'
recs=[json.load(open(os.path.join(RET,'records',f))) for f in sorted(os.listdir(os.path.join(RET,'records'))) if f.endswith('.json')]
nv=[r for r in recs if r['status']=='NOT VERIFIED']
L=[f"# Development zero verification: {title}", "",
   f"Mode: **{rep['mode']}**. Intake state: **{rep['state']}**.", "",
   "## Binding to the intake result", "",
   f"- Intake report file SHA-256: `{sha(INTAKE)}`",
   f"- Intake checker version: `{rep['version']}`, script SHA-256 `{rep['intake_script_sha256']}`",
   f"- Intake timestamp (UTC): {rep['timestamp_utc']}",
   f"- Report generated (UTC): {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}",
   f"- Package directory: `{rep['package_dir']}`", f"- Return directory: `{rep['return_dir']}`", "",
   "## Provenance", "",
   f"- Runner SHA-256: `{pv['runner_sha256']}`",
   f"- Zero routine SHA-256: `{pv['zero_routine_sha256']}`",
   f"- Frozen class list SHA-256: `{pv['class_list_sha256']}`",
   f"- Package manifest SHA-256: `{pv['package_manifest_sha256']}`",
   f"- Final record manifest SHA-256: `{pv['final_manifest_sha256']}`",
   f"- Scope identifiers SHA-256: `{pv['scope_identifiers_sha256']}`",
   f"- Canonical 30-record manifest SHA-256: `{pv['canonical_30_manifest_sha256']}`",
   f"- Reconciliation returned: {pv['reconciliation'] or 'not present'}", "",
   "## Accounting", "",
   "| Item | Count |", "|---|---:|",
   f"| Frozen-list classes | {c['frozen_list']} |", f"| Records present | {c['recorded']} |",
   f"| VERIFIED | {c['VERIFIED']} |", f"| NOT VERIFIED | {c['NOT VERIFIED']} |", f"| Pending | {c['pending']} |", "",
   "### NOT VERIFIED classes (original diagnostics preserved)", ""]
L+= [f"- `{r['class_key']}`: lowest zero {r.get('lowest_zero')}; argument count {r.get('count_chi')}; included zeros {r.get('predictor_zeros_chi')}; reason: {r.get('reason')}" for r in nv] or ["None."]
L+= ["", "### Incomplete attempts (not verification outcomes)", "",
     f"Attempt classes: {', '.join(ch['I_attempts_log'].get('attempt_classes',[])) or 'none'}.", "",
     "## Claim 1: Record integrity", "",
     f"- Scope code identifiers match the scope document: {ok('A_code_identifiers_match_scope')}.",
     f"- Frozen list well formed: {ok('B_frozen_list_wellformed')}.",
     f"- Records match the frozen list (names, keys, no duplicates, no orphans): {ok('C_records_set_matches_frozen_list')}.",
     f"- Final hash manifest covers exactly the records and matches their hashes: {ok('E_final_manifest')}.",
     f"- Canonical positions 1 to 30 unchanged since the checkpoint: {ok('F_canonical_30_preserved')}.", "",
     "## Claim 2: Classification consistency", "",
     "- Recorded statuses agree with the verification rule applied to each record's own diagnostics: see the locked reconciliation (check 7).",
     f"- Reason text agrees with status: {ok('H_reasons_match_status')}.",
     f"- Failure diagnostics preserved against fixed references: {ok('G_failures_preserved')}.",
     f"- Summary agrees with the records: {ok('D_summary_agrees')}.",
     f"- Returned reconciliation agrees with an independent recount: {ok('J_returned_reconciliation_agrees')}.", "",
     "## Claim 3: Numerical verification", "",
     "The runner performed the zero-finding and argument-principle verification described in the verification procedure for each class, and the status recorded for each class is the runner's result. This reconciliation did not re-perform the numerical computations. Claims 1 and 2 establish record integrity and internal consistency only. They do not establish that the zero computations were numerically correct."]
open(OUT,'w').write('\n'.join(L)+'\n')
print('wrote', OUT, '|', title)
