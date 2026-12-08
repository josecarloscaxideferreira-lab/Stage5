# Compares reproduced outputs with the frozen files. Tolerances as declared in README.md.
import json, numpy as np, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fp=json.load(open('frozen/predictions_stage5.json')); rp=json.load(open('outputs/predictions_reproduced.json'))
fo=json.load(open('frozen/observed_stage5.json')); ro=json.load(open('outputs/observed_reproduced.json'))
lines=["# Reproduction comparison (modulus 1155)","","Tolerances declared in README.md: predictions and observed <= 1e-10 relative; S-decisions exact.",""]
ok=True
lines.append("| quantity | max relative difference | within 1e-10 |"); lines.append("|---|---|---|")
for key in ['M100','M150','T100','T150','P150','S0']:
    diff=max(abs(rp[k][key]-fp[k][key])/max(abs(fp[k][key]),1e-300) for k in fp)
    lines.append(f"| {key} | {diff:.3e} | {'yes' if diff<=1e-10 else 'NO'} |"); ok&=diff<=1e-10
diffO=max(abs(ro[k]-fo[k])/abs(fo[k]) for k in fo)
lines.append(f"| O-bar (observed, all 20) | {diffO:.3e} | {'yes' if diffO<=1e-10 else 'NO'} |"); ok&=diffO<=1e-10
lines+=["",f"Overall numerical agreement within declared tolerances: {'YES' if ok else 'NO'}",""]
open('outputs/comparison_report.md','w').write("\n".join(lines)+"\n")
print("\n".join(lines))
