# Computes S0-S4 from the reproduced files using the frozen definitions, and compares them with the frozen decisions.
import json, numpy as np, os
from scipy.stats import spearmanr
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
def decisions(pred,obs):
    pred={int(k):v for k,v in pred.items()}; obs={int(k):v for k,v in obs.items()}
    ids=range(1,21)
    R150={i:obs[i]/pred[i]['P150'] for i in ids}; R100={i:obs[i]/(pred[i]['M100']+pred[i]['T100']) for i in ids}
    v=np.array([R150[i] for i in ids])
    s0=all(0.90<=pred[i]['S0']<=1.10 for i in ids)
    s1=bool(np.all((v>=0.95)&(v<=1.05)))
    s2=max(abs(R150[i]-R100[i]) for i in [1,7,11,15,19])<0.02
    agree=sum(np.sign(pred[b]['P150']-pred[a]['P150'])==np.sign(obs[b]-obs[a]) for a,b in [(2*k-1,2*k) for k in range(1,11)])
    s3=agree>=8
    rho,p=spearmanr([pred[i]['T150']/pred[i]['M150'] for i in ids],np.log([pred[i]['d'] for i in ids]))
    return dict(S0=bool(s0),S1=s1,S2=bool(s2),S3=bool(s3),S3_agree=int(agree),S4_rho=float(rho),R150_min=float(v.min()),R150_max=float(v.max()))
frozen=decisions(json.load(open('frozen/predictions_stage5.json')),json.load(open('frozen/observed_stage5.json')))
repro=decisions(json.load(open('outputs/predictions_reproduced.json')),json.load(open('outputs/observed_reproduced.json')))
print("frozen    :",frozen); print("reproduced:",repro)
print("decisions identical:", all(frozen[k]==repro[k] for k in ['S0','S1','S2','S3','S3_agree']))
json.dump({'frozen':frozen,'reproduced':repro},open('outputs/decisions_comparison.json','w'),indent=1)
