#!/usr/bin/env python3
# Reporting only (version 2). Adds frozen-list positions: for each conductor, the list positions of its classes and the
# positions already processed. Writes the script version and hashes into its own output. Does not touch the runner.
import csv, json, os, hashlib
VERSION='breakdown_records v2'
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
json.dump(out, open(os.path.join(HERE,'BREAKDOWN_v2_current.json'),'w'), indent=1, sort_keys=True)
print(VERSION, 'script sha256', out['script_sha256'][:16], '| class list sha256', out['class_list_sha256'][:16], '| completed', out['completed_total'], 'of', out['list_length'])
for c,v in out['by_conductor'].items():
    print(f"  conductor {int(c):5d}: list positions {v['list_positions'][0]:3d}-{v['list_positions'][1]:3d}  completed {v['completed']:2d} (V {v['verified']:2d}, NV {v['not_verified']})  pending {v['pending']:2d}  processed interval {v['processed_interval']}")
