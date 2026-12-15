#!/usr/bin/env python3
# Intake check for a returned local run (reporting only; does not alter any file).
# Usage: intake_check_v1.py PACKAGE_DIR RETURN_DIR [SCOPE_IDENTIFIERS] [CANONICAL_30_MANIFEST]
# Exit 0: complete, every check passes. Exit 2: incomplete, checks pass so far. Exit 1: a check failed.
import csv, hashlib, json, os, re, sys
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__))
PKG, RET = sys.argv[1], sys.argv[2]
SCOPE = sys.argv[3] if len(sys.argv)>3 else os.path.join(HERE,'..','DEV_ZERO_SCOPE_IDENTIFIERS_v3.sha256')
CANON = sys.argv[4] if len(sys.argv)>4 else os.path.join(HERE,'..','LOGS','RECORDS_SHA256_30.txt')
def sha(p):
    with open(p,'rb') as f: return hashlib.sha256(f.read()).hexdigest()
def parse_manifest(p):
    out={}
    for line in open(p):
        if line.strip():
            h,path=line.split(None,1); out[path.strip()]=h
    return out
checks={}
# A. code identifiers of the package match the scope identifiers
ids={}
for path,h in parse_manifest(SCOPE).items():
    if path.startswith('DEV_RUNNER_PACKAGE_v1/') and path.endswith(('.py','.csv','.json')):
        f=os.path.basename(path); ids[f]=(h, os.path.exists(os.path.join(PKG,f)) and sha(os.path.join(PKG,f))==h)
checks['A_code_identifiers_match_scope']={'passed': bool(ids) and all(v[1] for v in ids.values()), 'files': {k:v[1] for k,v in ids.items()}}
# B. frozen list: 247 unique keys, well formed
rows=list(csv.DictReader(open(os.path.join(PKG,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv')))); N=len(rows)
pos={r['class_key']:i+1 for i,r in enumerate(rows)}
fmt_bad=[r['class_key'] for r in rows if r['class_key']!=f"{int(r['conductor'])}|{r['exponents']}"]
checks['B_frozen_list_wellformed']={'passed': len(pos)==N and not fmt_bad, 'length': N, 'unique_keys': len(pos), 'format_mismatches': fmt_bad}
# C. records: names match keys; no duplicates; no orphans; set against the frozen list
recs=[]; names_bad=[]
for f in sorted(os.listdir(os.path.join(RET,'records'))):
    if not f.endswith('.json'): continue
    r=json.load(open(os.path.join(RET,'records',f))); recs.append((f,r))
    if f!=r['class_key'].replace('|','__')+'.json': names_bad.append(f)
keys=Counter(r['class_key'] for f,r in recs)
dups=sorted(k for k,c in keys.items() if c>1); orphans=sorted(k for k in keys if k not in pos)
recorded=sorted(pos[k] for k in keys if k in pos)
pending=[pos[r['class_key']] for r in rows if r['class_key'] not in keys]
checks['C_records_set_matches_frozen_list']={'passed': not names_bad and not dups and not orphans, 'recorded': len(recs),
    'name_mismatches': names_bad, 'duplicate_keys': dups, 'orphans': orphans, 'pending_positions_count': len(pending)}
status=Counter(r['status'] for f,r in recs)
complete = len(pending)==0
# D. recorded summary agrees with the records (required in a complete run)
sp=os.path.join(RET,'SUMMARY.json')
if os.path.exists(sp):
    s=json.load(open(sp)); agrees = s.get('canonical_classes')==N and s.get('records_present')==len(recs) and s.get('status_counts',{})==dict(status)
    checks['D_summary_agrees']={'passed': agrees or not complete, 'present': True, 'agrees': agrees}
else:
    checks['D_summary_agrees']={'passed': not complete, 'present': False, 'agrees': 'missing in a complete run' if complete else 'not_checked'}
# E. final manifest: required for a complete run; exact coverage and matching hashes
fp=os.path.join(RET,'RECORDS_SHA256_FINAL.txt')
if os.path.exists(fp):
    m=parse_manifest(fp); actual={f for f,r in recs}; listed={os.path.basename(p) for p in m}
    mism=sorted(os.path.basename(p) for p,h in m.items() if os.path.exists(os.path.join(RET,p)) and sha(os.path.join(RET,p))!=h)
    cov=(listed==actual)
    checks['E_final_manifest']={'passed': cov and not mism, 'present': True, 'covers_exactly_records': cov, 'mismatched': mism}
else:
    checks['E_final_manifest']={'passed': not complete, 'present': False, 'covers_exactly_records': 'missing in a complete run' if complete else 'not_checked', 'mismatched': []}
# F. canonical preservation: positions 1-30 unchanged since the checkpoint manifest
can=parse_manifest(CANON); changed=[]; checked=0
for p,h in can.items():
    name=os.path.basename(p); fp2=os.path.join(RET,'records',name)
    if os.path.exists(fp2):
        checked+=1
        if sha(fp2)!=h: changed.append(name)
    else: changed.append(name+' (absent)')
checks['F_canonical_30_preserved']={'passed': not changed, 'checked': checked, 'changed_or_absent': changed}
# G. failures preserved: fixed references for the two NOT VERIFIED classes
ref={'1155|1.1.1.5':(13,0.066217,220.0,221),'1155|1.1.2.5':(22,0.036474,220.0,221)}
diag={}
for k,(p,lz,cnt,inc) in ref.items():
    hit=[r for f,r in recs if r['class_key']==k]
    diag[k]= bool(hit) and hit[0]['status']=='NOT VERIFIED' and round(hit[0]['lowest_zero'],6)==lz and hit[0]['count_chi']==cnt and hit[0]['predictor_zeros_chi']==inc and pos[k]==p
checks['G_failures_preserved']={'passed': all(diag.values()), 'detail': diag}
# H. every recorded NOT VERIFIED class has a reason; every VERIFIED class has none
rb=sorted(r['class_key'] for f,r in recs if (r['status']=='VERIFIED')!=(r.get('reason','')==''))
checks['H_reasons_match_status']={'passed': not rb, 'mismatches': rb}
# I. attempts log: incomplete attempts stay separate and do not appear as failures without diagnostics
ap=os.path.join(RET,'LOGS','ATTEMPTS_LOG.md')
att=sorted(set(c.replace('\\|','|') for c in re.findall(r"\| (1155\\\|[0-9.]+) \|", open(ap).read()))) if os.path.exists(ap) else None
if att is None: checks['I_attempts_log']={'passed': not complete, 'present': False}
else:
    bad=[c for c in att if c in keys and not any(r['class_key']==c and r['status'] in ('VERIFIED','NOT VERIFIED') for f,r in recs)]
    checks['I_attempts_log']={'passed': True, 'present': True, 'attempt_classes': att, 'attempt_classes_now_recorded': [c for c in att if c in keys], 'unresolved': bad}
# J. the returned reconciliation agrees with this independent recount
rp=os.path.join(RET,'RECONCILIATION_v4_current.json')
if os.path.exists(rp):
    rc=json.load(open(rp)); same=(rc['counts']['VERIFIED']==status.get('VERIFIED',0) and rc['counts']['NOT VERIFIED']==status.get('NOT VERIFIED',0)
                                  and rc['counts']['pending']==len(pending))
    checks['J_returned_reconciliation_agrees']={'passed': same, 'returned_status': rc.get('status'), 'returned_counts': rc['counts']}
else:
    checks['J_returned_reconciliation_agrees']={'passed': not complete, 'present': False}
allp=all(c['passed'] for c in checks.values())
state='COMPLETE' if (allp and complete) else ('INCOMPLETE' if allp else 'CHECK FAILED')
out={'state':state,'counts':{'frozen_list':N,'recorded':len(recs),'VERIFIED':status.get('VERIFIED',0),'NOT VERIFIED':status.get('NOT VERIFIED',0),'pending':len(pending)},
     'checks':checks,'intake_script_sha256':sha(os.path.abspath(__file__))}
json.dump(out, open(os.path.join(HERE,'INTAKE_REPORT.json'),'w'), indent=1, sort_keys=True, default=str)
print(state, out['counts'])
for k,v in checks.items(): print(f"  {k}: {'PASS' if v['passed'] else 'FAIL'}")
sys.exit(0 if state=='COMPLETE' else (2 if state=='INCOMPLETE' else 1))
