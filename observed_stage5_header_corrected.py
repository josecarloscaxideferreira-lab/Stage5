# Observed-statistic script for Stage 5 (modulus 1155). Originally frozen before release; RUN ONCE after release
# (protocol B4-B5). The statistic here is the frozen truncated S' (prime powers k <= 3). See the amendment
# STAGE5_PROTOCOL_AMENDMENT_1.md for the full-prime-power sensitivity analysis. Header corrected; code unchanged.
import numpy as np, json, math, sys
sys.path.insert(0,'.')
from stage5_code import conductor, dl3, dl5, dl7, dl11
P_all=np.load('/home/claude/primes/primes18.npy').astype(np.int64)
P=P_all[(P_all<=10**8)&(P_all%3!=0)&(P_all%5!=0)&(P_all%7!=0)&(P_all%11!=0)]
xs=np.logspace(5,7,600); ys=10*xs
def idxs(a): return np.searchsorted(P,a,side='right')
nx,ny=idxs(xs),idxs(ys); nxsq,nysq=idxs(np.sqrt(xs)),idxs(np.sqrt(ys)); nxcu,nycu=idxs(xs**(1/3)),idxs(ys**(1/3))
pred=json.load(open('predictions_stage5.json'))
sample=json.load(open('sample_5.json'))
out={}
for sid in range(1,21):
    j3,k5,l7,e11=sample[str(sid)]
    phase=(j3*dl3[P%3]/2 + k5*dl5[P%5]/4 + l7*dl7[P%7]/6 + e11*dl11[P%11]/10)
    chi=np.exp(2j*np.pi*phase)
    c1=np.cumsum(chi); c2=np.cumsum(chi**2); c3=np.cumsum(chi**3)
    Sp=lambda n,nsq,ncu: c1[n-1]+0.5*c2[nsq-1]+(1/3)*c3[ncu-1]
    Sx=Sp(nx,nxsq,nxcu); Sy=Sp(ny,nysq,nycu)
    O=np.abs(Sy-Sx)**2*np.log(xs)/(ny-nx)
    out[sid]=float(np.mean(O))
json.dump(out,open('observed_stage5.json','w'),indent=1)
print("observed computed (only after release)")
