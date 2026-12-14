#!/usr/bin/env python3
# Reporting only (version 3; adds a contiguity and consistency check). Adds frozen-list positions: for each conductor, the list positions of its classes and the
# positions already processed. Writes the script version and hashes into its own output. Does not touch the runner.
import csv, json, os, hashlib
VERSION='breakdown_records v3'
HERE=os.path.dirname(os.path.abspath(__file__))
PKG='/home/claude/handoff/DEV_RUNNER_PACKAGE_v1'
CL=os.path.join(PKG,'DEVELOPMENT_CALIBRATION_CLASS_LIST.csv')
def sha(p):
    with open(p,'rb') as f: return hashlib.sha256(f.read()).hexdigest()
rows=list(csv.DictReader(open(CL)))
pos={r['class_key']:i+1 for i,r in enumerate(rows)}           # 1-based position in the frozen list
recs={}
for f in os.listdir(os.path.join(PKG,'records')):
    if f.endswith('.json'):
        r=json.load(open(os.path.join(PKG,'records',f))); recs[r['class_key']]=r
groups={}
for r in rows:
    c=int(r['conductor']); g=groups.setdefault(c,{'classes':0,'positions':[],'done_positions':[],'verified':0,'not_verified':0})
    g['classes']+=1; g['positions'].append(pos[r['class_key']])
    rec=recs.get(r['class_key'])
    if rec:
        g['done_positions'].append(pos[r['class_key']])
        g['verified' if rec['status']=='VERIFIED' else 'not_verified']+=1
out={'version':VERSION,'script_sha256':sha(os.path.abspath(__file__)),'class_list_sha256':sha(CL),
     'list_length':len(rows),'completed_total':len(recs),'by_conductor':{}}
for c,g in sorted(groups.items()):
    dp=sorted(g['done_positions'])
    out['by_conductor'][str(c)]={'classes':g['classes'],'list_positions':[min(g['positions']),max(g['positions'])],
        'completed':len(dp),'verified':g['verified'],'not_verified':g['not_verified'],'pending':g['classes']-len(dp),
        'completed_list_positions':dp,'processed_interval':[dp[0],dp[-1]] if dp else None,
        'not_verified_list_positions':sorted(pos[k] for k,r in recs.items() if r['status']!='VERIFIED' and pos[k] in g['positions'])}
# Consistency check. The runner walks the frozen list in order, so the completed positions must be exactly 1..N
# with no gaps and no duplicates. Each record file name must equal its class key.
completed_positions=sorted(pos[k] for k in recs if k in pos)
N=len(rows)
expected=list(range(1,len(completed_positions)+1))
gaps=sorted(set(range(1,max(completed_positions)+1))-set(completed_positions)) if completed_positions else []
dups=sorted({p for p in completed_positions if completed_positions.count(p)>1})
orphans=sorted(k for k in recs if k not in pos)
name_mismatch=sorted(f for f in os.listdir(os.path.join(PKG,'records')) if f.endswith('.json') and
                     f != (json.load(open(os.path.join(PKG,'records',f)))['class_key'].replace('|','__')+'.json'))
out['consistency']={'completed_positions_are_contiguous_prefix': completed_positions==expected,
    'gaps_inside_processed_range': gaps, 'duplicate_positions': dups, 'records_not_in_frozen_list': orphans,
    'file_names_not_matching_class_key': name_mismatch,
    'passed': completed_positions==expected and not gaps and not dups and not orphans and not name_mismatch}
json.dump(out, open(os.path.join(HERE,'BREAKDOWN_v3_current.json'),'w'), indent=1, sort_keys=True)
print('consistency passed:', out['consistency']['passed'], '| gaps', gaps, '| duplicates', dups, '| orphans', orphans, '| name mismatches', name_mismatch)
print(VERSION, 'script sha256', out['script_sha256'][:16], '| class list sha256', out['class_list_sha256'][:16], '| completed', out['completed_total'], 'of', out['list_length'])
for c,v in out['by_conductor'].items():
    print(f"  conductor {int(c):5d}: list positions {v['list_positions'][0]:3d}-{v['list_positions'][1]:3d}  completed {v['completed']:2d} (V {v['verified']:2d}, NV {v['not_verified']})  pending {v['pending']:2d}  processed interval {v['processed_interval']}")
