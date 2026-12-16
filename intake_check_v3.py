#!/usr/bin/env python3
# Intake check v3 for a returned local run (reporting only). v3 adds: the canonical 30-record manifest is pinned in production;
# every intake writes a SHA-256 sidecar so the report can detect later edits. Earlier versions are retained.
# Usage: intake_check_v2.py PACKAGE_DIR RETURN_DIR [--test SCOPE_FILE CANON_MANIFEST]
# Production (default): the scope identifiers file must be the canonical one (pinned SHA-256 below) and must list every
# required code identifier, including the frozen class list. Test mode (--test) is marked TEST in its output and can never
# produce a final report.
# Exit 0: COMPLETE. Exit 2: INCOMPLETE with checks passing so far. Exit 1: refused or a check failed.
import csv, datetime, hashlib, json, os, re, sys
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__))
CANON_SCOPE=os.path.abspath(os.path.join(HERE,'..','DEV_ZERO_SCOPE_IDENTIFIERS_v3.sha256'))
CANON_30=os.path.abspath(os.path.join(HERE,'..','LOGS','RECORDS_SHA256_30.txt'))
PINNED_SCOPE_SHA='29885fb82df1e8e1a7852e83ce6d794a44798629d8288183b1183503cd1fe004'   # SHA-256 of the canonical scope identifiers file
PINNED_CANON30_SHA='8f1246730dbf6d3080e65522431139418965dc6045fe07c49723794042e516cb'   # SHA-256 of the canonical 30-record manifest
def sha(p):
    with open(p,'rb') as f: return hashlib.sha256(f.read()).hexdigest()
def parse_manifest(p):
    out={}
    for line in open(p):
        if line.strip():
            h,path=line.split(None,1); out[path.strip()]=h
    return out
args=sys.argv[1:]
test = '--test' in args
if test: args.remove('--test')
PKG, RET = args[0], args[1]
SCOPE = args[2] if len(args)>2 else CANON_SCOPE
CANON = args[3] if len(args)>3 else CANON_30
REQ_PROD = {'dev_verify_run.py','zeros_v2.py','stage5_code.py','MANIFEST_v1.json','DEVELOPMENT_CALIBRATION_CLASS_LIST.csv'}
REQ_TEST = {'dev_verify_run.py','zeros_v2.py','stage5_code.py','MANIFEST_v1.json'}
scope_sha=sha(SCOPE)
if not test and (os.path.abspath(CANON)!=CANON_30 or sha(CANON)!=PINNED_CANON30_SHA):
    print('REFUSED: the canonical 30-record manifest is not the pinned one. Use --test only for test runs.'); sys.exit(1)
if not test and (os.path.abspath(SCOPE)!=CANON_SCOPE or scope_sha!=PINNED_SCOPE_SHA):
    print('REFUSED: the scope identifiers file is not the canonical, pinned one. Use --test only for test runs.'); sys.exit(1)
mode = 'TEST' if test else 'PRODUCTION'
checks={}
# A. the scope lists every required code identifier, and each matches its file in the package
scope_map={}
for path,h in parse_manifest(SCOPE).items():
    if path.startswith('DEV_RUNNER_PACKAGE_v1/'): scope_map[os.path.basename(path)]=h
required = REQ_TEST if test else REQ_PROD
missing_req = sorted(required - set(scope_map))
ids={}
for f in sorted(required):
    if f in scope_map:
        p=os.path.join(PKG,f); ids[f]=(os.path.exists(p) and sha(p)==scope_map[f])
checks['A_code_identifiers_match_scope']={'passed': not missing_req and bool(ids) and all(ids.values()),
    'required_but_not_in_scope': missing_req, 'files': ids}
# B. frozen list: 247 unique, well formed (length taken from the list itself)
rows=list(csv.DictReader(open(os.path.join(PKG,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv')))); N=len(rows)
pos={r['class_key']:i+1 for i,r in enumerate(rows)}
fmt_bad=[r['class_key'] for r in rows if r['class_key']!=f"{int(r['conductor'])}|{r['exponents']}"]
checks['B_frozen_list_wellformed']={'passed': len(pos)==N and not fmt_bad, 'length': N, 'unique_keys': len(pos), 'format_mismatches': fmt_bad}
# C. records: names match keys; no duplicates; no orphans
recs=[]; names_bad=[]
for f in sorted(os.listdir(os.path.join(RET,'records'))):
    if not f.endswith('.json'): continue
    r=json.load(open(os.path.join(RET,'records',f))); recs.append((f,r))
    if f!=r['class_key'].replace('|','__')+'.json': names_bad.append(f)
keys=Counter(r['class_key'] for f,r in recs)
dups=sorted(k for k,c in keys.items() if c>1); orphans=sorted(k for k in keys if k not in pos)
pending=[pos[r['class_key']] for r in rows if r['class_key'] not in keys]
checks['C_records_set_matches_frozen_list']={'passed': not names_bad and not dups and not orphans,'recorded': len(recs),
    'name_mismatches': names_bad,'duplicate_keys': dups,'orphans': orphans,'pending_count': len(pending)}
status=Counter(r['status'] for f,r in recs)
complete = len(pending)==0
# D. summary agrees with the records; required in a complete run
sp=os.path.join(RET,'SUMMARY.json')
if os.path.exists(sp):
    s=json.load(open(sp)); agrees = s.get('canonical_classes')==N and s.get('records_present')==len(recs) and s.get('status_counts',{})==dict(status)
    checks['D_summary_agrees']={'passed': agrees or not complete,'present': True,'agrees': agrees}
else:
    checks['D_summary_agrees']={'passed': not complete,'present': False,'agrees': 'missing in a complete run' if complete else 'not_checked'}
# E. final manifest: required in a complete run; exact coverage; hashes match
fp=os.path.join(RET,'RECORDS_SHA256_FINAL.txt'); final_sha=None
if os.path.exists(fp):
    final_sha=sha(fp); m=parse_manifest(fp); actual={f for f,r in recs}; listed={os.path.basename(p) for p in m}
    mism=sorted(os.path.basename(p) for p,h in m.items() if os.path.exists(os.path.join(RET,p)) and sha(os.path.join(RET,p))!=h)
    cov=(listed==actual)
    checks['E_final_manifest']={'passed': cov and not mism,'present': True,'covers_exactly_records': cov,'mismatched': mism}
else:
    checks['E_final_manifest']={'passed': not complete,'present': False,'covers_exactly_records': 'missing in a complete run' if complete else 'not_checked','mismatched': []}
# F. canonical positions 1-30 unchanged since the checkpoint
can=parse_manifest(CANON); changed=[]; checked=0
for p,h in can.items():
    name=os.path.basename(p); q=os.path.join(RET,'records',name)
    if os.path.exists(q):
        checked+=1
        if sha(q)!=h: changed.append(name)
    else: changed.append(name+' (absent)')
checks['F_canonical_30_preserved']={'passed': not changed,'checked': checked,'changed_or_absent': changed}
# G. the two preserved failures, against fixed references
ref={'1155|1.1.1.5':(13,0.066217,220.0,221),'1155|1.1.2.5':(22,0.036474,220.0,221)}
diag={}
for k,(p,lz,cnt,inc) in ref.items():
    hit=[r for f,r in recs if r['class_key']==k]
    diag[k]= bool(hit) and hit[0]['status']=='NOT VERIFIED' and round(hit[0]['lowest_zero'],6)==lz and hit[0]['count_chi']==cnt and hit[0]['predictor_zeros_chi']==inc and pos[k]==p
checks['G_failures_preserved']={'passed': all(diag.values()),'detail': diag}
# H. reasons agree with status
rb=sorted(r['class_key'] for f,r in recs if (r['status']=='VERIFIED')!=(r.get('reason','')==''))
checks['H_reasons_match_status']={'passed': not rb,'mismatches': rb}
# I. attempts log
ap=os.path.join(RET,'LOGS','ATTEMPTS_LOG.md')
if os.path.exists(ap):
    att=sorted(set(c.replace('\\|','|') for c in re.findall(r"\| (1155\\\|[0-9.]+) \|", open(ap).read())))
    checks['I_attempts_log']={'passed': True,'present': True,'attempt_classes': att,'attempt_classes_now_recorded': [c for c in att if c in keys]}
else:
    checks['I_attempts_log']={'passed': not complete,'present': False}
# J. returned reconciliation agrees with the independent recount; its version and hash are recorded
rp=os.path.join(RET,'RECONCILIATION_v4_current.json'); rec_info=None
if os.path.exists(rp):
    rc=json.load(open(rp)); rec_info={'version': rc.get('version'),'script_sha256': rc.get('script_sha256'),'file_sha256': sha(rp),'status': rc.get('status')}
    same=(rc['counts']['VERIFIED']==status.get('VERIFIED',0) and rc['counts']['NOT VERIFIED']==status.get('NOT VERIFIED',0) and rc['counts']['pending']==len(pending))
    checks['J_returned_reconciliation_agrees']={'passed': same,'returned_status': rc.get('status'),'returned_counts': rc['counts']}
else:
    checks['J_returned_reconciliation_agrees']={'passed': not complete,'present': False}
allp=all(c['passed'] for c in checks.values())
state='COMPLETE' if (allp and complete) else ('INCOMPLETE' if allp else 'CHECK FAILED')
prov={'runner_sha256': sha(os.path.join(PKG,'dev_verify_run.py')) if os.path.exists(os.path.join(PKG,'dev_verify_run.py')) else None,
      'zero_routine_sha256': sha(os.path.join(PKG,'zeros_v2.py')) if os.path.exists(os.path.join(PKG,'zeros_v2.py')) else None,
      'class_list_sha256': sha(os.path.join(PKG,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv')),
      'package_manifest_sha256': sha(os.path.join(PKG,'MANIFEST_v1.json')) if os.path.exists(os.path.join(PKG,'MANIFEST_v1.json')) else None,
      'final_manifest_sha256': final_sha,'reconciliation': rec_info,'scope_identifiers_sha256': scope_sha,'canonical_30_manifest_sha256': sha(CANON)}
out={'version':'intake_check_v3','mode':mode,'state':state,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
     'package_dir':os.path.abspath(PKG),'return_dir':os.path.abspath(RET),
     'counts':{'frozen_list':N,'recorded':len(recs),'VERIFIED':status.get('VERIFIED',0),'NOT VERIFIED':status.get('NOT VERIFIED',0),'pending':len(pending)},
     'provenance':prov,'checks':checks,'intake_script_sha256':sha(os.path.abspath(__file__))}
outname='INTAKE_REPORT_TEST.json' if test else 'INTAKE_REPORT.json'
json.dump(out, open(os.path.join(HERE,outname),'w'), indent=1, sort_keys=True, default=str)
open(os.path.join(HERE,outname+'.sha256'),'w').write(f"{sha(os.path.join(HERE,outname))}  {outname}\n")
print(mode, state, out['counts'])
for k,v in checks.items(): print(f"  {k}: {'PASS' if v['passed'] else 'FAIL'}")
sys.exit(0 if state=='COMPLETE' else (2 if state=='INCOMPLETE' else 1))
