#!/usr/bin/env python3
"""Independent fail-closed calibration verifier v1.8. Manifest-relative paths; Decimal arithmetic."""
import sys, os, json, csv, hashlib, re
from decimal import Decimal, getcontext
getcontext().prec = 60
TOL = Decimal("1e-12")
UNAVAILABLE = "UNAVAILABLE"
POOL = ["class_key","conjugate_key","canonical","conductor","parity","is_real","status",
        "eligible_D","eligible_F","exclusion_reason","O_full","P_D","P_F"]
FROZEN = ["class_key","conductor","parity","is_real"]
RESIDUAL = ["class_key","log_O","log_P_D","log_P_F","L_D","L_F"]
SCHEMA = ("D and F predictions are required for eligible classes only; "
          "excluded classes carry the exact token UNAVAILABLE in both prediction fields")
NUMBER = re.compile(r"[+-]?(?:[0-9]+\.[0-9]*|\.[0-9]+|[0-9]+)(?:[eE][+-]?[0-9]+)?")

class Bad(Exception): pass
def stop(message): raise Bad(message)
def pairs_unique(pairs):
    out = {}
    for k,v in pairs:
        if k in out: stop(f"duplicate JSON object key {k!r}")
        out[k] = v
    return out
def reject_constant(value): stop(f"non-standard JSON constant {value!r}")
def load_json(path, decimal=False):
    kw = {"object_pairs_hook": pairs_unique, "parse_constant": reject_constant}
    if decimal: kw.update(parse_int=Decimal, parse_float=Decimal)
    try:
        with open(path, encoding="utf-8") as f: return json.load(f, **kw)
    except Bad: raise
    except Exception as e: stop(f"cannot read JSON {path}: {e}")
def sha(data): return hashlib.sha256(data).hexdigest()
def path_for(manifest_path, value):
    if not isinstance(value,str) or not value: stop("manifest path must be a non-empty string")
    return value if os.path.isabs(value) else os.path.join(os.path.dirname(os.path.abspath(manifest_path)),value)
def csv_checked(path, expected, label):
    if not isinstance(expected,str) or not re.fullmatch(r"[0-9a-fA-F]{64}",expected): stop(f"invalid SHA-256 for {label}")
    try:
        with open(path,"rb") as f: raw=f.read()
        if sha(raw).lower()!=expected.lower(): stop(f"input hash mismatch: {label}")
        rows=list(csv.reader(raw.decode("utf-8").splitlines(),strict=True))
    except Bad: raise
    except Exception as e: stop(f"cannot read {label}: {e}")
    if not rows: stop(f"{label} is empty")
    header=rows[0]
    if len(header)!=len(set(header)): stop(f"{label} has duplicate column names")
    for line,row in enumerate(rows[1:],2):
        if len(row)!=len(header): stop(f"{label} malformed row {line}: expected {len(header)}, found {len(row)}")
    return header,rows[1:]
def dec(token, where, positive=False):
    if not isinstance(token,str) or NUMBER.fullmatch(token) is None: stop(f"malformed numeric token in {where}: {token!r}")
    value=Decimal(token)
    if not value.is_finite(): stop(f"non-finite value in {where}")
    if positive and value<=0: stop(f"non-positive value in {where}")
    return value
def minimum(n): return -((-4*n)//5)
def derive(manifest_path):
    m=load_json(manifest_path)
    if not isinstance(m,dict): stop("manifest root must be an object")
    fs=m.get("frozen_pool"); ps=m.get("pool_table")
    if not isinstance(fs,dict) or not isinstance(ps,dict): stop("manifest frozen_pool and pool_table must be objects")
    n=fs.get("expected_count")
    if isinstance(n,bool) or not isinstance(n,int) or n<=0: stop("frozen_pool.expected_count must be a positive integer")
    fh,fr=csv_checked(path_for(manifest_path,fs.get("path")),fs.get("sha256"),"frozen pool")
    if any(c not in fh for c in FROZEN): stop("frozen pool is missing required columns")
    fi={c:fh.index(c) for c in FROZEN}; frozen={}
    for row in fr:
        key=row[fi["class_key"]]
        if not key or key in frozen: stop(f"empty or duplicate frozen class_key {key!r}")
        meta={c:row[fi[c]] for c in ("conductor","parity","is_real")}
        if not all(meta.values()) or meta["is_real"] not in ("True","False"): stop(f"invalid frozen metadata for {key!r}")
        frozen[key]=meta
    if len(frozen)!=n: stop("frozen row count differs from expected_count")
    ph,pr=csv_checked(path_for(manifest_path,ps.get("path")),ps.get("sha256"),"pool table")
    if len(ph)!=len(POOL) or set(ph)!=set(POOL): stop("pool columns differ from specification")
    pi={c:ph.index(c) for c in POOL}; seen=set(); rows=[]
    for row in pr:
        key=row[pi["class_key"]]
        if not key or key in seen: stop(f"empty or duplicate pool class_key {key!r}")
        seen.add(key)
        if key not in frozen: stop(f"unexpected pool class identifier {key!r}")
        meta=frozen[key]
        for c in ("conductor","parity","is_real"):
            if row[pi[c]]!=meta[c]: stop(f"frozen/pool metadata disagreement for {key!r}: {c}")
        status,ed,ef=(row[pi[c]] for c in ("status","eligible_D","eligible_F"))
        if ed not in ("True","False") or ef not in ("True","False"): stop(f"invalid eligibility flag for {key!r}")
        eligible=status=="VERIFIED" and ed=="True" and ef=="True"
        pd,pf=row[pi["P_D"]],row[pi["P_F"]]
        reason=row[pi["exclusion_reason"]]
        if eligible:
            if pd==UNAVAILABLE or pf==UNAVAILABLE or reason: stop(f"eligible row {key!r} has unavailable prediction or exclusion reason")
        else:
            if pd!=UNAVAILABLE or pf!=UNAVAILABLE or not reason: stop(f"excluded class {key!r} must have UNAVAILABLE predictions and an exclusion reason")
        obs=dec(row[pi["O_full"]],f"O_full {key}",True)
        rows.append({"key":key,"eligible":eligible,"meta":meta,"O":obs,
                     "PD":dec(pd,f"P_D {key}",True) if eligible else None,
                     "PF":dec(pf,f"P_F {key}",True) if eligible else None})
    if len(rows)!=n or seen!=set(frozen):
        stop(f"pool class-key set/count differs from frozen manifest; missing={sorted(set(frozen)-seen)}")
    eligible=sorted((r for r in rows if r["eligible"]),key=lambda r:r["key"])
    if not eligible: stop("no eligible classes")
    expected={}
    for r in eligible:
        a,b,c=r["O"].ln(),r["PD"].ln(),r["PF"].ln()
        expected[r["key"]]={"log_O":a,"log_P_D":b,"log_P_F":c,"L_D":a-b,"L_F":a-c}
    keys=[r["key"] for r in eligible]; count=len(keys)
    ad=sum((expected[k]["L_D"] for k in keys),Decimal(0))/count
    af=sum((expected[k]["L_F"] for k in keys),Decimal(0))/count
    conditions={
      "A_overall_eligibility":count>=minimum(n),
      "B1_conductor_coverage":{v["conductor"] for v in frozen.values()} <= {r["meta"]["conductor"] for r in eligible},
      "B2_real_character_coverage":any(r["meta"]["is_real"]=="True" for r in eligible),
      "B3_non_real_coverage":any(r["meta"]["is_real"]=="False" for r in eligible)}
    return {"manifest":m,"frozen":frozen,"keys":keys,"n":count,"n_pool":len(rows),
            "n_excluded":len(rows)-count,"expected":expected,"conditions":conditions,
            "alphas":{"alpha_D":ad,"alpha_F":af,"alpha_common":(ad+af)/2}}
def dtext(x): return format(x,"E")
def constants_check(outdir,e):
    p=os.path.join(outdir,"CALIBRATION_CONSTANTS.json")
    if not os.path.exists(p): stop("no constants file")
    c=load_json(p,decimal=True)
    if not isinstance(c,dict): stop("constants root must be an object")
    worst=Decimal(0)
    for name,value in e["alphas"].items():
        stored=c.get(name)
        if not isinstance(stored,Decimal) or not stored.is_finite(): stop(f"{name} is not a finite JSON number")
        diff=abs(stored-value); worst=max(worst,diff)
        if diff>TOL: stop(f"{name} differs beyond 1e-12")
    return f"PASS (three Decimal constants within 1e-12; max difference {dtext(worst)})",c
def residual_check(outdir,e):
    p=os.path.join(outdir,"CALIBRATION_RESIDUALS.csv")
    try:
        with open(p,encoding="utf-8",newline="") as f: table=list(csv.reader(f,strict=True))
    except Exception as x: stop(f"cannot read residual file: {x}")
    if not table or table[0]!=RESIDUAL: stop("residual header differs from specification")
    body=table[1:]
    for i,row in enumerate(body,2):
        if len(row)!=len(RESIDUAL): stop(f"malformed residual row {i}")
    if [r[0] for r in body]!=e["keys"]: stop("residual class identifiers differ from eligible set")
    worst=Decimal(0)
    for row in body:
        expected=e["expected"][row[0]]
        for i,name in enumerate(RESIDUAL[1:],1):
            diff=abs(dec(row[i],f"{name} {row[0]}")-expected[name]); worst=max(worst,diff)
            if diff>TOL: stop(f"residual {name} differs beyond 1e-12 for {row[0]!r}")
    return f"PASS ({len(body)} classes; six columns checked; max difference {dtext(worst)})"
def eligible_check(c,outdir,e):
    problems=[]
    if c.get("eligible_class_keys")!=e["keys"]: problems.append("eligible class keys differ")
    for name,value in (("n_eligible",e["n"]),("n_pool",e["n_pool"]),("n_excluded",e["n_excluded"])):
        if c.get(name)!=Decimal(value): problems.append(f"{name} differs")
    if c.get("prediction_schema")!=SCHEMA: problems.append("prediction schema differs")
    inputs=c.get("inputs")
    if not isinstance(inputs,dict) or inputs.get("frozen_pool_sha256")!=e["manifest"]["frozen_pool"].get("sha256") or inputs.get("pool_table_sha256")!=e["manifest"]["pool_table"].get("sha256"):
        problems.append("input hashes differ from manifest")
    readiness=c.get("readiness")
    if not isinstance(readiness,dict) or readiness.get("outcome")!="PASS": problems.append("constants do not record readiness PASS")
    try: report=load_json(os.path.join(outdir,"READINESS_REPORT.json"))
    except Exception: report=None
    if not isinstance(report,dict) or report.get("conditions")!=e["conditions"] or report.get("readiness_pass") is not True:
        problems.append("readiness report missing or differs from recomputed conditions")
    failed=[k for k,v in e["conditions"].items() if not v]
    if failed: problems.append(f"readiness conditions fail: {failed}")
    if problems: stop("; ".join(problems))
    return f"PASS ({e['n']} eligible; exact partition; frozen metadata consistent; readiness recomputed)"
def main(manifest,outdir):
    try: e=derive(manifest)
    except Exception as x:
        print(f"CONSTANTS_AGREE: FAIL (input derivation failed: {type(x).__name__}: {x})")
        print("RESIDUALS_AGREE: FAIL (independent inputs unavailable)")
        print("ELIGIBLE_SET_AGREE: FAIL (independent inputs unavailable)")
        return 2
    statuses={}; c=None
    try: statuses["CONSTANTS_AGREE"],c=constants_check(outdir,e)
    except Exception as x: statuses["CONSTANTS_AGREE"]=f"FAIL ({type(x).__name__}: {x})"
    try: statuses["RESIDUALS_AGREE"]=residual_check(outdir,e)
    except Exception as x: statuses["RESIDUALS_AGREE"]=f"FAIL ({type(x).__name__}: {x})"
    try:
        if c is None: stop("constants file not accepted")
        statuses["ELIGIBLE_SET_AGREE"]=eligible_check(c,outdir,e)
    except Exception as x: statuses["ELIGIBLE_SET_AGREE"]=f"FAIL ({type(x).__name__}: {x})"
    for label in ("CONSTANTS_AGREE","RESIDUALS_AGREE","ELIGIBLE_SET_AGREE"): print(f"{label}: {statuses[label]}")
    return 0 if all(v.startswith("PASS") for v in statuses.values()) else 2
if __name__=="__main__":
    if len(sys.argv)!=3:
        print("usage: CALIBRATION_VERIFY_v1.8.py MANIFEST.json OUTDIR",file=sys.stderr); sys.exit(3)
    try: code=main(sys.argv[1],sys.argv[2])
    except BaseException as x:
        print(f"CONSTANTS_AGREE: FAIL (unexpected failure: {type(x).__name__})")
        print("RESIDUALS_AGREE: FAIL (unexpected failure)")
        print("ELIGIBLE_SET_AGREE: FAIL (unexpected failure)")
        code=2
    sys.exit(code)
