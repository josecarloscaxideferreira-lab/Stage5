import sys
src=open('corr_odd.py').read()
head=src[:src.index('X=np.logspace')]
exec(head)
import numpy as np
def E_arith_pw(x):
    lo,hi=0.2*x,min(N,1.8*x)
    i0,i1=np.searchsorted(P,lo),np.searchsorted(P,hi,side='right')
    n=P[i0:i1]; l=logP[i0:i1]
    m=(pp_n>=lo)&(pp_n<=hi); n=np.concatenate([n,pp_n[m]]); l=np.concatenate([l,pp_l[m]])
    w=l*np.exp(-((n/x-1)/SIG)**2); r=n%30
    v={a: float(np.sum(w[r==a])) for a in SPOKES+[1]}
    return {a: v[a]-v[1] for a in SPOKES}
X=np.logspace(5,8,GRID)
R={'bincount':{a:np.empty(GRID) for a in SPOKES}, 'pairwise':{a:np.empty(GRID) for a in SPOKES}}
for i,x in enumerate(X):
    es=E_spec(x); eb=E_arith(x); ep=E_arith_pw(x)
    for a in SPOKES:
        R['bincount'][a][i]=eb[a]-es[a]; R['pairwise'][a][i]=ep[a]-es[a]
print("top-100 grid points, rms residual: bincount vs pairwise")
for a in SPOKES:
    b=np.sqrt(np.mean(R['bincount'][a][-100:]**2)); p=np.sqrt(np.mean(R['pairwise'][a][-100:]**2))
    print(f"  spoke {a:>2}: bincount {b:.3e}   pairwise {p:.3e}   ratio {b/p:.2f}")
