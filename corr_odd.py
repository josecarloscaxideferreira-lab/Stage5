import numpy as np, json, math, time, sys
from scipy.special import roots_legendre
from zeros2 import make, labels
SIG=float(sys.argv[1]); TMAX=float(sys.argv[2]); MODE=sys.argv[3]; GRID=int(sys.argv[4]) if len(sys.argv)>4 else 500
SPOKES=[7,11,13,17,19,23,29]; N=int(1.8e8)
names=[l[0] for l in labels]
def chival(nm,n):
    _,q,m=[l for l in labels if l[0]==nm][0]; return complex(make(q,m)[n%q])
CHI={nm:{a:chival(nm,a) for a in [1]+SPOKES} for nm in names}
REAL={'chi3','chi5_sq','chi3_chi5_sq'}; EVEN={'chi5_sq','chi3_chi5','chi3_chi5_conjugate'}
PAIRS=[('chi5','chi5_conjugate'),('chi3_chi5','chi3_chi5_conjugate')]
STARP={'chi3':[2,5],'chi5_sq':[2,3],'chi3_chi5_sq':[2],'chi5':[2,3],'chi5_conjugate':[2,3],'chi3_chi5':[2],'chi3_chi5_conjugate':[2]}
Z={k:np.array([g for g in v if g<=TMAX]) for k,v in json.load(open('zeros_mixed180.json')).items()}
xg,wg=roots_legendre(6000); t=xg-0.2
wu=np.exp(-((np.exp(t)-1)/SIG)**2)
Mh={k:(wu[None,:]*np.exp((0.5+1j*Z[k][:,None])*t[None,:])*wg[None,:]).sum(1) for k in Z}
w0=float((wu*wg).sum())
P=np.load('primes18.npy').astype(np.int64); logP=np.log(P.astype(float))
pp_n=[];pp_l=[]
for p in P[P<=int(N**0.5)]:
    pk=int(p)*int(p)
    while pk<=N: pp_n.append(pk); pp_l.append(math.log(int(p))); pk*=int(p)
pp_n=np.array(pp_n,dtype=np.int64); pp_l=np.array(pp_l)
def Psi(x,k):
    return np.sum(np.exp((0.5+1j*Z[k])*math.log(x))*Mh[k])+(w0/2 if k in EVEN else 0)
def imprim(x,nm):
    tot=0j
    for p in STARP[nm]:
        v=chival(nm,p); kk=1
        while p**kk<=2*x:
            tot+=math.log(p)*v**kk*math.exp(-(((p**kk)/x-1)/SIG)**2); kk+=1
    return tot
ODD={'chi3','chi3_chi5_sq','chi5','chi5_conjugate'}
ODD_TERM=('odd' in sys.argv[5:]) if len(sys.argv)>5 else False
wm1=float((wu*np.exp(-t)*wg).sum())          # w-hat(-1)
print('w-hat(-1)=',round(wm1,6),' odd term on:',ODD_TERM)
def E_spec(x):
    Pv={k:Psi(x,k) for k in Z}; out={}
    for a in SPOKES:
        tot=0.0
        for nm in REAL: tot+=-0.25*((CHI[nm][a]-1)*Pv[nm]).real
        for n1,n2 in PAIRS:
            c=CHI[n1][a].conjugate()-1; cb=CHI[n2][a].conjugate()-1
            tot+=-0.25*((c*Pv[n1]).real+(cb*Pv[n2]).real)
        if MODE=='full':
            for nm in names:
                c=(CHI[nm][a]-1) if nm in REAL else CHI[nm][a].conjugate()-1
                tot+=-0.125*(c*imprim(x,nm)).real
        if ODD_TERM:
            for nm in ODD:
                tot+=(1/8)*(np.conj(CHI[nm][a])-1).real*(-wm1/x)
        out[a]=tot
    return out
def E_arith(x):
    lo,hi=0.2*x,min(N,1.8*x)
    i0,i1=np.searchsorted(P,lo),np.searchsorted(P,hi,side='right')
    n=P[i0:i1]; l=logP[i0:i1]
    m=(pp_n>=lo)&(pp_n<=hi); n=np.concatenate([n,pp_n[m]]); l=np.concatenate([l,pp_l[m]])
    w=l*np.exp(-((n/x-1)/SIG)**2)
    vals=np.bincount(n%30,weights=w,minlength=30)
    return {a:float(vals[a]-vals[1]) for a in SPOKES}
X=np.logspace(5,8,GRID)
Ear={a:np.empty(GRID) for a in SPOKES}; Esp={a:np.empty(GRID) for a in SPOKES}
t0=time.time()
for i,x in enumerate(X):
    ea=E_arith(x); es=E_spec(x)
    for a in SPOKES: Ear[a][i]=ea[a]; Esp[a][i]=es[a]
print(f"sigma={SIG} tmax={TMAX} mode={MODE} w0={w0:.5f} time={time.time()-t0:.1f}s")
print("spoke | rho | rmsRes | std | relRMS")
for a in SPOKES:
    rho=float(np.corrcoef(Ear[a],Esp[a])[0,1]); rr=float(np.sqrt(np.mean((Ear[a]-Esp[a])**2))); sd=float(Ear[a].std())
    print(f"{a:>5} | {rho:.6f} | {rr:.4e} | {sd:.2f} | {rr/sd:.4e}")
np.savez(f"sig{SIG}_{MODE}.npz",X=X,**{f"ar{a}":Ear[a] for a in SPOKES},**{f"sp{a}":Esp[a] for a in SPOKES})
