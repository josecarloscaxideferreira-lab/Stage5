#!/usr/bin/env python3
# Reconciliation of the development zero-verification run against the frozen 247-class list (reporting only).
# Exit 0: complete (247 accounted, 0 pending) and every check passes. Exit 2: incomplete, checks pass so far. Exit 1: a check fails.
import csv, hashlib, json, os, re, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(HERE)
PKG=sys.argv[1] if len(sys.argv)>1 else os.path.join(ROOT,'DEV_RUNNER_PACKAGE_v1')
LOGS=os.path.join(ROOT,'LOGS')
def sha(p):
    with open(p,'rb') as f: return hashlib.sha256(f.read()).hexdigest()
CL=os.path.join(PKG,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv')
rows=list(csv.DictReader(open(CL))); N=len(rows)
pos={r['class_key']:i+1 for i,r in enumerate(rows)}
recs={}
for f in sorted(os.listdir(os.path.join(PKG,'records'))):
    if f.endswith('.json'):
        r=json.load(open(os.path.join(PKG,'records',f))); recs[r['class_key']]=(f,r)
checks={}
# 1. every frozen-list position accounted for: recorded or pending, and no record outside the list
recorded={k for k in recs if k in pos}
orphans=sorted(k for k in recs if k not in pos)
pending=[pos[r['class_key']] for r in rows if r['class_key'] not in recs]
checks['1_all_positions_accounted']={'passed': not orphans and len(recorded)+len(pending)==N, 'recorded': len(recorded), 'pending': len(pending), 'orphans': orphans}
# 2. every class has exactly one classification; file names match class keys (no duplicates, no silent omissions)
bad_names=[f for f,(name,r) in [(k,v) for k,v in recs.items()] for f in [] ] 
name_mismatch=sorted(name for k,(name,r) in recs.items() if name!=k.replace('|','__')+'.json')
classes={}
for k,(name,r) in recs.items(): classes[k]=r['status']
checks['2_single_classification']={'passed': not name_mismatch and all(v in ('VERIFIED','NOT VERIFIED') for v in classes.values()), 'name_mismatches': name_mismatch}
# 3. failures and original diagnostics preserved (reference values from the checkpoint)
ref={'1155|1.1.1.5':{'lowest_zero':0.066217,'count_chi':220.0,'predictor_zeros_chi':221,'position':13},
     '1155|1.1.2.5':{'lowest_zero':0.036474,'count_chi':220.0,'predictor_zeros_chi':221,'position':22}}
diag={}
for k,want in ref.items():
    if k not in recs: diag[k]='missing'; continue
    r=recs[k][1]
    diag[k]= (r['status']=='NOT VERIFIED' and round(r['lowest_zero'],6)==want['lowest_zero'] and r['count_chi']==want['count_chi']
              and r['predictor_zeros_chi']==want['predictor_zeros_chi'] and pos[k]==want['position'])
checks['3_failures_and_diagnostics_preserved']={'passed': all(v is True for v in diag.values()), 'detail': diag}
# 4. incomplete attempts documented separately and never counted as failures
att=open(os.path.join(LOGS,'ATTEMPTS_LOG.md')).read()
att_classes=sorted(set(re.findall(r"\| (1155\\\|[0-9.]+) \|", att)))
att_classes=[c.replace('\\|','|') for c in att_classes]
as_failure=[c for c in att_classes if c in recs and recs[c][1]['status']=='NOT VERIFIED' and c not in ref]
checks['4_attempts_separate']={'passed': not as_failure, 'incomplete_attempt_classes': att_classes,
    'attempt_classes_recorded_as_not_verified_without_diagnostics': as_failure,
    'attempt_classes_currently_pending': [c for c in att_classes if c not in recs]}
# 5. canonical record hashes unchanged since checkpoint; completed positions form a contiguous prefix
man={}
for line in open(os.path.join(LOGS,'RECORDS_SHA256_30.txt')):
    h,p=line.split(None,1); man[os.path.basename(p.strip())]=h
changed=[]
for k,(name,r) in recs.items():
    if name in man and sha(os.path.join(PKG,'records',name))!=man[name]: changed.append(name)
done_pos=sorted(pos[k] for k in recs if k in pos)
gaps=sorted(set(range(1,max(done_pos)+1))-set(done_pos)) if done_pos else []
checks['5_hashes_and_contiguity']={'passed': not changed and not gaps, 'checkpoint_records_changed': changed, 'gaps_in_completed_prefix': gaps,
    'checkpoint_records_checked': len([n for n in man if os.path.exists(os.path.join(PKG,'records',n))])}
# 6. counts reconcile to the frozen list
v=sum(1 for s in classes.values() if s=='VERIFIED'); nv=sum(1 for s in classes.values() if s=='NOT VERIFIED')
summ=json.load(open(os.path.join(PKG,'SUMMARY.json'))) if os.path.exists(os.path.join(PKG,'SUMMARY.json')) else None
match = summ is None or (summ['canonical_classes']==N and summ['status_counts'].get('VERIFIED',0)==v and summ['status_counts'].get('NOT VERIFIED',0)==nv)
checks['6_counts_reconcile']={'passed': v+nv+len(pending)==N and match, 'verified': v, 'not_verified': nv, 'pending': len(pending), 'frozen_list_length': N, 'summary_agrees': match}
all_pass=all(c['passed'] for c in checks.values())
complete = all_pass and len(pending)==0
status='COMPLETE' if complete else ('INCOMPLETE' if all_pass else 'CHECK FAILED')
out={'status':status,'script_sha256':sha(os.path.abspath(__file__)),'class_list_sha256':sha(CL),'frozen_list_length':N,
     'counts':{'VERIFIED':v,'NOT VERIFIED':nv,'completed':v+nv,'pending':len(pending)},'checks':checks}
json.dump(out, open(os.path.join(HERE,'RECONCILIATION_current.json'),'w'), indent=1, sort_keys=True, default=str)
print(status, '| counts', out['counts'], '| script', out['script_sha256'][:16], '| list', out['class_list_sha256'][:16])
for name,c in checks.items(): print(f"  {name}: {'PASS' if c['passed'] else 'FAIL'}")
sys.exit(0 if complete else (2 if all_pass else 1))
