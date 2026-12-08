# Reproduction copy of frozen/predict_stage5.py. Only path changes (see DIFF_predict.txt).
# Prediction and S0 script for Stage 5 (zeros and density model only). Executed inline before this file was saved;
# the code below is the code that was executed. It uses no prime-sum data.
import numpy as np, json, math, hashlib, sys
sys.path.insert(0,'reproduce')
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
pred={}
for i in range(1,21):
    r=recs[i]; d=r['chi']['d']
    gam=np.concatenate([np.array(r['chi']['zeros']),-np.array(r['conj']['zeros'])]); rho=0.5+1j*gam
    Delta=li_asym(rho[None,:]*np.log(ys)[:,None])-li_asym(rho[None,:]*np.log(xs)[:,None])
    out={'id':i,'d':d}
    for H in (100,150):
        m=np.abs(gam)<=H
        out[f'M{H}']=float(np.mean(np.abs(Delta[:,m].sum(1))**2*np.log(xs)/den))
        I0,I1=tail_int(d,H)
        out[f'T{H}']=float(np.mean(2*(A*I0-B*I1)*np.log(xs)/den))
        out[f'P{H}']=out[f'M{H}']+out[f'T{H}']
    mb=(np.abs(gam)>100)&(np.abs(gam)<=150)
    Wb=float(np.mean(np.sum(np.abs(Delta[:,mb])**2,axis=1)*np.log(xs)/den))
    dens=lambda g:(1/(2*np.pi))*np.log(d*g/(2*np.pi))
    edges=np.linspace(100.0,150.0,200); J0=J1=0.0
    for a,b in zip(edges[:-1],edges[1:]):
        J0+=quad(lambda g: dens(g)/(0.25+g*g),a,b,limit=200)[0]
        J1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),a,b,limit=200)[0]
    Wd=float(np.mean(2*(A*J0-B*J1)*np.log(xs)/den))
    out['S0']=Wb/Wd; out['W_block']=Wb; out['W_dens']=Wd; out['n_block']=int(mb.sum())
    pred[i]=out
json.dump(pred,open('outputs/predictions_reproduced.json','w'),indent=1)
print("written; sha256", hashlib.sha256(open('outputs/predictions_reproduced.json','rb').read()).hexdigest())
