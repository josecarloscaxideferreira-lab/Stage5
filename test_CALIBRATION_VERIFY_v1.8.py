#!/usr/bin/env python3
"""Synthetic regression tests only; does not read or modify project data."""
import csv, hashlib, json, os, subprocess, sys, tempfile
from decimal import Decimal, getcontext
getcontext().prec=60
SCRIPT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"CALIBRATION_VERIFY_v1.8.py")
FH=["class_key","conductor","parity","is_real"]
PH=["class_key","conjugate_key","canonical","conductor","parity","is_real","status",
    "eligible_D","eligible_F","exclusion_reason","O_full","P_D","P_F"]
RH=["class_key","log_O","log_P_D","log_P_F","L_D","L_F"]
SCHEMA=("D and F predictions are required for eligible classes only; "
        "excluded classes carry the exact token UNAVAILABLE in both prediction fields")
def write_csv(path,rows):
    with open(path,"w",encoding="utf-8",newline="") as f: csv.writer(f,lineterminator="\n").writerows(rows)
    with open(path,"rb") as f: return hashlib.sha256(f.read()).hexdigest()
def make(root):
    frozen=[FH,["A","5","even","True"],["B","5","even","False"],["C","7","odd","False"],
            ["D","7","odd","True"],["E","11","even","False"]]
    fhash=write_csv(os.path.join(root,"frozen.csv"),frozen)
    records=[
      ["A","","True","5","even","True","VERIFIED","True","True","","10","5","4"],
      ["B","","True","5","even","False","VERIFIED","True","True","","12","6","5"],
      ["C","","True","7","odd","False","VERIFIED","True","True","","14","7","6"],
      ["D","","True","7","odd","True","NOT_VERIFIED","False","False","not verified","16","UNAVAILABLE","UNAVAILABLE"],
      ["E","","True","11","even","False","VERIFIED","True","True","","18","9","8"]]
    phash=write_csv(os.path.join(root,"pool.csv"),[PH]+records)
    manifest={"frozen_pool":{"path":"frozen.csv","sha256":fhash,"expected_count":5},
              "pool_table":{"path":"pool.csv","sha256":phash}}
    mp=os.path.join(root,"manifest.json")
    with open(mp,"w",encoding="utf-8") as f: json.dump(manifest,f)
    vals={}
    for r in records:
        if r[6]=="VERIFIED" and r[7]==r[8]=="True":
            a,b,c=Decimal(r[10]).ln(),Decimal(r[11]).ln(),Decimal(r[12]).ln()
            vals[r[0]]=[a,b,c,a-b,a-c]
    keys=["A","B","C","E"]
    ad=sum((vals[k][3] for k in keys),Decimal(0))/4
    af=sum((vals[k][4] for k in keys),Decimal(0))/4
    # Emit true JSON numbers so the verifier's parse_int/parse_float Decimal path is tested.
    const=(f'{{"alpha_D":{ad},"alpha_F":{af},"alpha_common":{(ad+af)/2},'
      f'"eligible_class_keys":{json.dumps(keys)},"n_eligible":4,"n_pool":5,"n_excluded":1,'
      f'"prediction_schema":{json.dumps(SCHEMA)},'
      f'"inputs":{{"frozen_pool_sha256":{json.dumps(fhash)},"pool_table_sha256":{json.dumps(phash)}}},'
      f'"readiness":{{"outcome":"PASS"}}}}')
    with open(os.path.join(root,"CALIBRATION_CONSTANTS.json"),"w",encoding="utf-8") as f:f.write(const)
    with open(os.path.join(root,"CALIBRATION_RESIDUALS.csv"),"w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow(RH)
        for k in keys:w.writerow([k]+[str(x) for x in vals[k]])
    conditions={"A_overall_eligibility":True,"B1_conductor_coverage":True,
                "B2_real_character_coverage":True,"B3_non_real_coverage":True}
    with open(os.path.join(root,"READINESS_REPORT.json"),"w",encoding="utf-8") as f:
        json.dump({"conditions":conditions,"readiness_pass":True},f)
    return mp
def update_pool(root,mutate):
    path=os.path.join(root,"pool.csv")
    with open(path,encoding="utf-8",newline="") as f: rows=list(csv.reader(f))
    mutate(rows); digest=write_csv(path,rows)
    mp=os.path.join(root,"manifest.json")
    with open(mp,encoding="utf-8") as f:m=json.load(f)
    m["pool_table"]["sha256"]=digest
    with open(mp,"w",encoding="utf-8") as f:json.dump(m,f)
def update_frozen(root,mutate):
    path=os.path.join(root,"frozen.csv")
    with open(path,encoding="utf-8",newline="") as f: rows=list(csv.reader(f))
    mutate(rows); digest=write_csv(path,rows)
    mp=os.path.join(root,"manifest.json")
    with open(mp,encoding="utf-8") as f:m=json.load(f)
    m["frozen_pool"]["sha256"]=digest
    with open(mp,"w",encoding="utf-8") as f:json.dump(m,f)
def run(mutator=None):
    with tempfile.TemporaryDirectory() as root:
        mp=make(root)
        if mutator:mutator(root)
        r=subprocess.run([sys.executable,SCRIPT,mp,root],capture_output=True,text=True)
        lines=r.stdout.strip().splitlines()
        assert len(lines)==3,(r.returncode,r.stdout,r.stderr)
        return r.returncode,lines,r.stderr
def must_fail(label,mutator,needle):
    code,lines,_=run(mutator)
    assert code==2 and len(lines)==3,(label,code,lines)
    assert any(needle in line for line in lines),(label,lines)
    print("PASS:",label)
def main():
    code,lines,err=run()
    assert code==0 and all(": PASS" in x for x in lines),(code,lines,err)
    print("PASS: synthetic control")
    must_fail("duplicate pool key",lambda r:update_pool(r,lambda x:x.__setitem__(5,x[1][:])),"duplicate pool class_key")
    must_fail("missing pool member",lambda r:update_pool(r,lambda x:x.pop()),"pool class-key set/count")
    must_fail("frozen metadata disagreement",lambda r:update_pool(r,lambda x:x[1].__setitem__(4,"bad")),"metadata disagreement")
    must_fail("malformed frozen row",lambda r:update_frozen(r,lambda x:x[1].append("extra")),"malformed row")
    must_fail("non-finite observed value",lambda r:update_pool(r,lambda x:x[1].__setitem__(10,"NaN")),"malformed numeric token")
    def dupjson(root):
        path=os.path.join(root,"CALIBRATION_CONSTANTS.json")
        with open(path,encoding="utf-8") as f:text=f.read()
        cut=text.rfind("}")
        with open(path,"w",encoding="utf-8") as f:f.write(text[:cut]+',"alpha_D":0'+text[cut:])
    must_fail("duplicate JSON key",dupjson,"duplicate JSON object key")
    def badres(root):
        path=os.path.join(root,"CALIBRATION_RESIDUALS.csv")
        with open(path,encoding="utf-8",newline="") as f: rows=list(csv.reader(f))
        rows[1][1]="NaN"
        with open(path,"w",encoding="utf-8",newline="") as f:csv.writer(f,lineterminator="\n").writerows(rows)
    code,lines,_=run(badres)
    assert code==2 and "RESIDUALS_AGREE: FAIL" in lines[1],lines
    print("PASS: non-finite residual")
    def badreadiness(root):
        path=os.path.join(root,"READINESS_REPORT.json")
        with open(path,encoding="utf-8") as f:x=json.load(f)
        x["readiness_pass"]=False
        with open(path,"w",encoding="utf-8") as f:json.dump(x,f)
    code,lines,_=run(badreadiness)
    assert code==2 and "ELIGIBLE_SET_AGREE: FAIL" in lines[2],lines
    print("PASS: readiness report mismatch")
    print("ALL SYNTHETIC TESTS PASSED")
if __name__=="__main__":main()
