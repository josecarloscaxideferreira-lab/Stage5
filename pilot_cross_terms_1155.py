# DEVELOPMENT-DATA PILOT (not held-out evidence). Measures the cross-term (phase-resolved) share of the zero-based
# prediction for modulus 1155, and the error of the diagonal-only predictor D versus the full predictor F.
# Uses the frozen li normalisation of the Stage 5 prediction so that errors are comparable with the frozen R150.
import numpy as np, json, math, os, warnings
warnings.filterwarnings('ignore')
from scipy.integrate import quad
from scipy.special import expi
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
P_all=np.load('data/primes_1p8e8.npy').astype(np.int64)
P=P_all[(P_all<=10**8)&(P_all%3!=0)&(P_all%5!=0)&(P_all%7!=0)&(P_all%11!=0)]
xs=np.logspace(5,7,600); ys=10*xs; L=math.log(10)
den=expi(np.log(ys))-expi(np.log(xs))
A=ys/np.log(ys)**2+xs/np.log(xs)**2; B=2*np.sqrt(10)*xs/(np.log(ys)*np.log(xs))
def li_asym(w):
    term=np.ones_like(w); s=np.ones_like(w); best=np.full(w.shape,np.inf,dtype=complex)
    for k in range(1,25):
        term=term*k/w; m=np.abs(term)<np.abs(best); s=np.where(m,s+term,s); best=np.where(m,term,best)
    return np.exp(w)/w*s
def tail_int(d,lo,hi=2000.0):
    dens=lambda g:(1/(2*np.pi))*np.log(d*g/(2*np.pi))
    edges=np.linspace(lo,hi,400); I0=I1=0.0
    for a,b in zip(edges[:-1],edges[1:]):
        I0+=quad(lambda g: dens(g)/(0.25+g*g),a,b,limit=200)[0]; I1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),a,b,limit=200)[0]
    I0+=quad(lambda g: dens(g)/(0.25+g*g),hi,np.inf,limit=200)[0]; I1+=quad(lambda g: dens(g)*np.cos(g*L)/(0.25+g*g),hi,np.inf,limit=200)[0]
    return I0,I1
pred=json.load(open('frozen/predictions_stage5.json')); obs=json.load(open('frozen/observed_stage5.json'))
out=[]
for sid in range(1,21):
    z=json.load(open(f'zeros5/char_{sid:02d}.json')); d=z['chi']['d']
    gam=np.concatenate([np.array(z['chi']['zeros']),-np.array(z['conj']['zeros'])]); rho=0.5+1j*gam
    m=np.abs(gam)<=150; rr=rho[m]
    Delta=li_asym(rr[None,:]*np.log(ys)[:,None])-li_asym(rr[None,:]*np.log(xs)[:,None])
    Mf=(np.abs(Delta.sum(1))**2*np.log(xs)/den).mean()        # full (F, cross terms included)
    Md=((np.abs(Delta)**2).sum(1)*np.log(xs)/den).mean()      # diagonal only (D)
    I0,I1=tail_int(d,150.0); Tm=(2*(A*I0-B*I1)*np.log(xs)/den).mean()
    O=obs[str(sid)]; P150=pred[str(sid)]['P150']
    out.append(dict(id=sid,d=d,cross_share=(Mf-Md)/Mf,diag_error=float(O/(Md+Tm)-1),full_error=float(O/P150-1)))
    print(sid,d,f"{(Mf-Md)/Mf:+.2%}",f"{O/(Md+Tm)-1:+.2%}",f"{O/P150-1:+.3%}",flush=True)
json.dump(out,open('outputs/pilot_cross_terms_1155_development.json','w'),indent=1)
cs=np.array([o['cross_share'] for o in out]); de=np.array([o['diag_error'] for o in out]); fe=np.array([o['full_error'] for o in out])
print(f"SUMMARY cross share median {np.median(cs):+.2%} range {cs.min():+.2%}..{cs.max():+.2%}; diag error median {np.median(de):+.2%} range {de.min():+.2%}..{de.max():+.2%}; full error range {fe.min():+.3%}..{fe.max():+.3%}")
