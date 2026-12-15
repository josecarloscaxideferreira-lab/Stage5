#!/usr/bin/env python3
# Generates the final accounting report from a returned run and its intake result. Reporting only.
# Usage: make_final_report_v1.py RETURN_DIR INTAKE_REPORT.json OUTPUT.md
import json, os, sys, re
from collections import Counter
RET, INTAKE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
rep=json.load(open(INTAKE)); c=rep['counts']; ch=rep['checks']
recs=[json.load(open(os.path.join(RET,'records',f))) for f in sorted(os.listdir(os.path.join(RET,'records'))) if f.endswith('.json')]
nv=[r for r in recs if r['status']=='NOT VERIFIED']
pos={}
rows=[l.split(',')[0] for l in open(os.path.join(RET,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv'))] if os.path.exists(os.path.join(RET,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv')) else None
def ok(name): return 'PASS' if ch[name]['passed'] else 'FAIL'
lines=[]
lines.append(f"# Development zero verification: final accounting report")
lines.append("")
lines.append(f"Intake state: **{rep['state']}**. Intake script SHA-256: `{rep['intake_script_sha256']}`.")
lines.append("")
lines.append("## Accounting")
lines.append("")
lines.append("| Item | Count |\n|---|---:|")
lines.append(f"| Frozen-list classes | {c['frozen_list']} |")
lines.append(f"| Records present | {c['recorded']} |")
lines.append(f"| VERIFIED | {c['VERIFIED']} |")
lines.append(f"| NOT VERIFIED | {c['NOT VERIFIED']} |")
lines.append(f"| Pending | {c['pending']} |")
lines.append("")
lines.append("### NOT VERIFIED classes (original diagnostics preserved)")
lines.append("")
if nv:
    for r in nv:
        lines.append(f"- `{r['class_key']}`: lowest zero {r.get('lowest_zero')}; argument count {r.get('count_chi')}; included zeros {r.get('predictor_zeros_chi')}; reason: {r.get('reason')}")
else:
    lines.append("None.")
lines.append("")
lines.append("### Incomplete attempts (not verification outcomes)")
lines.append("")
att=ch.get('I_attempts_log',{})
lines.append(f"Attempt classes: {', '.join(att.get('attempt_classes',[])) or 'none'}. Still pending: {', '.join(att.get('unresolved',[])) or 'none'}.")
lines.append("")
lines.append("## Claim 1: Record integrity")
lines.append("")
lines.append(f"- Scope code identifiers match the scope document: {ok('A_code_identifiers_match_scope')}.")
lines.append(f"- Frozen list well formed: {ok('B_frozen_list_wellformed')}.")
lines.append(f"- Records match the frozen list (names, keys, no duplicates, no orphans): {ok('C_records_set_matches_frozen_list')}.")
lines.append(f"- Final hash manifest covers exactly the records and matches their hashes: {ok('E_final_manifest')}.")
lines.append(f"- Canonical positions 1 to 30 unchanged since the checkpoint: {ok('F_canonical_30_preserved')}.")
lines.append("")
lines.append("## Claim 2: Classification consistency")
lines.append("")
lines.append(f"- Recorded statuses agree with the verification rule applied to each record's own diagnostics: see reconciliation v4 (check 7).")
lines.append(f"- Reason text agrees with status: {ok('H_reasons_match_status')}.")
lines.append(f"- Failure diagnostics preserved against fixed references: {ok('G_failures_preserved')}.")
lines.append(f"- Summary agrees with the records: {ok('D_summary_agrees')}.")
lines.append(f"- Returned reconciliation agrees with an independent recount: {ok('J_returned_reconciliation_agrees')}.")
lines.append("")
lines.append("## Claim 3: Numerical verification")
lines.append("")
lines.append("The runner performed the zero-finding and argument-principle verification described in the verification procedure for each class, and the status recorded for each class is the runner's result. This reconciliation did not re-perform the numerical computations. Claims 1 and 2 establish record integrity and internal consistency only. They do not establish that the zero computations were numerically correct.")
open(OUT,'w').write('\n'.join(lines)+'\n')
print('wrote', OUT, '| state', rep['state'])
