# predict_stage6_cnt_v1.py: Stage 5 predictor with the protocol's count normalisation cnt_d(x) in place of the li difference.
# Only the normalising denominator changes. Validated: P100 and P150 agree with diag_denominator.json (count) to 2.6e-16.
# Prediction and S0 script for Stage 5 (zeros and density model only). Executed inline before this file was saved;
# the code below is the code that was executed. It uses no prime-sum data.
import numpy as np, json, math, hashlib, sys
sys.path.insert(0,'.')
from stage5_code import primitive_vals, zeros_upto, N_formula
from scipy.integrate import quad
from scipy.special import expi
recs={i:json.load(open(f'zeros5/char_{i:02d}.json')) for i in range(1,21)}
xs=np.logspace(5,7,600); ys=10*xs; L=math.log(10)
den=expi(np.log(ys))-expi(np.log(xs))
A=ys/np.log(ys)**2+xs/np.log(xs)**2; B=2*np.sqrt(10)*xs/(np.log(ys)*np.log(xs))
def li_asym(w):
    term=np.ones_like(w); s=np.ones_like(w); best=np.full(w.shape,np.inf,dtype=complex)
    for k in range(1,25):
        term=term*k/w; m=np.abs(term)<np.abs(best)
        s=np.where(m,s+term,s); best=np.where(m,term,best)
    return np.exp(w)/w*s
def tail_int(d,lo,hi=2000.0):
    dens=lambda g:(1/(2*np.pi))*np.log(d*g/(2*np.pi))
    edges=np.linspace(lo,hi,400); I0=I1=0.0
    for a,b in zip(edges[:-1],edges[1:]):
        I0+=quad(lambda g: dens(g)/(0.25+g*g),a,b,limit=200)[0]
        I1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),a,b,limit=200)[0]
    I0+=quad(lambda g: dens(g)/(0.25+g*g),hi,np.inf,limit=200)[0]
    I1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),hi,np.inf,limit=200)[0]
    return I0,I1

_P=np.load('data/primes_1p8e8.npy').astype(np.int64); _P=_P[_P<=10**8]
def cnt_arr(d):
    dp=[p for p in range(2,d+1) if d%p==0 and all(p%q for q in range(2,int(p**0.5)+1))]
    m=np.ones(len(_P),bool)
    for p in dp: m&=(_P%p!=0)
    Pd=_P[m]
    return (np.searchsorted(Pd,ys,side='right')-np.searchsorted(Pd,xs,side='right')).astype(float)
pred={}
for i in range(1,21):
    r=recs[i]; d=r['chi']['d']
    gam=np.concatenate([np.array(r['chi']['zeros']),-np.array(r['conj']['zeros'])]); rho=0.5+1j*gam
    Delta=li_asym(rho[None,:]*np.log(ys)[:,None])-li_asym(rho[None,:]*np.log(xs)[:,None])
    den_c=cnt_arr(d)
    out={'id':i,'d':d}
    for H in (100,150):
        m=np.abs(gam)<=H
        out[f'M{H}']=float(np.mean(np.abs(Delta[:,m].sum(1))**2*np.log(xs)/den_c))
        I0,I1=tail_int(d,H)
        out[f'T{H}']=float(np.mean(2*(A*I0-B*I1)*np.log(xs)/den_c))
        out[f'P{H}']=out[f'M{H}']+out[f'T{H}']
    mb=(np.abs(gam)>100)&(np.abs(gam)<=150)
    Wb=float(np.mean(np.sum(np.abs(Delta[:,mb])**2,axis=1)*np.log(xs)/den_c))
    dens=lambda g:(1/(2*np.pi))*np.log(d*g/(2*np.pi))
    edges=np.linspace(100.0,150.0,200); J0=J1=0.0
    for a,b in zip(edges[:-1],edges[1:]):
        J0+=quad(lambda g: dens(g)/(0.25+g*g),a,b,limit=200)[0]
        J1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),a,b,limit=200)[0]
    Wd=float(np.mean(2*(A*J0-B*J1)*np.log(xs)/den_c))
    out['S0']=Wb/Wd; out['W_block']=Wb; out['W_dens']=Wd; out['n_block']=int(mb.sum())
    pred[i]=out
json.dump(pred,open('predictions_stage5.json','w'),indent=1)
print("written; sha256", hashlib.sha256(open('predictions_stage5.json','rb').read()).hexdigest())
