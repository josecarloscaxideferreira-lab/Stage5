# POST HOC DIAGNOSTIC, NOT PART OF THE FROZEN VERDICT.
# Replaces the frozen k <= 3 prime-power sum with the full sum J(x) = sum over p^k <= x of chi(p)^k / k (all k),
# keeping the frozen predictions, grid and count denominator. Reports S1, S2, S3 under this convention.
import numpy as np, json, math, os, sys, warnings
warnings.filterwarnings('ignore')
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
sys.path.insert(0,'reproduce')
from stage5_code import dl3,dl5,dl7,dl11
P_all=np.load('data/primes_1p8e8.npy').astype(np.int64)
P=P_all[(P_all<=10**8)&(P_all%3!=0)&(P_all%5!=0)&(P_all%7!=0)&(P_all%11!=0)]
xs=np.logspace(5,7,600); ys=10*xs
nx,ny=np.searchsorted(P,xs,side='right'),np.searchsorted(P,ys,side='right'); cnt=(ny-nx).astype(float)
K=int(math.floor(math.log(1e8,2)))
pred=json.load(open('outputs/predictions_reproduced.json'))
sample=json.load(open('frozen/sample_5.json'))
OJ={}
for sid in range(1,21):
    j3,k5,l7,e11=sample[str(sid)]
    phase=j3*dl3[P%3]/2+k5*dl5[P%5]/4+l7*dl7[P%7]/6+e11*dl11[P%11]/10
    chi=np.exp(2j*np.pi*phase)
    cum={}
    for k in range(1,K+1):
        m=int(np.sum(P<=1e8**(1/k)))
        if m>0: cum[k]=np.cumsum(chi[:m]**k/k)
    def J(x):
        out=np.zeros(len(x),complex)
        for k,c in cum.items():
            n=np.searchsorted(P,x**(1/k),side='right')
            out+=np.where(n>0,c[np.maximum(n-1,0)],0)
        return out
    OJ[sid]=float(np.mean(np.abs(J(ys)-J(xs))**2*np.log(xs)/cnt))
    print(f"id {sid:2d}: full-J observed {OJ[sid]:.6f}", flush=True)
R150={i:OJ[i]/pred[str(i)]['P150'] for i in range(1,21)}
R100={i:OJ[i]/(pred[str(i)]['M100']+pred[str(i)]['T100']) for i in range(1,21)}
v=np.array([R150[i] for i in range(1,21)])
s1=bool(np.all((v>=0.95)&(v<=1.05)))
s2=bool(max(abs(R150[i]-R100[i]) for i in [1,7,11,15,19])<0.02)
agree=int(sum(np.sign(pred[str(b)]['P150']-pred[str(a)]['P150'])==np.sign(OJ[b]-OJ[a]) for a,b in [(2*k-1,2*k) for k in range(1,11)]))
res={'observed_full_J':OJ,'R150':R150,'R100':R100,'S1':s1,'S2':s2,'S3_agree':agree,'R150_min':float(v.min()),'R150_max':float(v.max())}
json.dump(res,open('outputs/diag_fullJ.json','w'),indent=1)
print(f"full-J (post hoc): S1 {'PASS' if s1 else 'FAIL'} range {v.min():.4f}-{v.max():.4f}; S2 {'PASS' if s2 else 'FAIL'}; S3 {agree}/10")
