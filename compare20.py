import numpy as np, json, math
from scipy.integrate import quad
P_all=np.load('primes18.npy').astype(np.int64)
P=P_all[P_all>7]                       # primes not dividing 630, up to 1.8e8
dl9=np.zeros(9,int); dl5=np.zeros(5,int); dl7=np.zeros(7,int)
for k in range(6): dl9[pow(2,k,9)]=k
for k in range(4): dl5[pow(2,k,5)]=k
for k in range(6): dl7[pow(3,k,7)]=k
xs=np.logspace(5,8,600)
n_x=np.searchsorted(P,xs,side='right'); n_sq=np.searchsorted(P,np.sqrt(xs),side='right'); n_cu=np.searchsorted(P,xs**(1/3),side='right')
t1,t2=np.log(1e5),np.log(1e8); L=t2-t1
def I(D):
    D=np.asarray(D,float); out=np.ones_like(D,dtype=complex); nz=np.abs(D)>1e-12
    out[nz]=(np.exp(1j*D[nz]*t2)-np.exp(1j*D[nz]*t1))/(1j*D[nz]*L); return out
def tail(d,H): return quad(lambda g:(1/(2*np.pi))*np.log(d*g/(2*np.pi))/(0.25+g*g),H,np.inf,limit=200)[0]
def observed(j,k,l):
    chi=np.exp(2j*np.pi*(j*dl9[P%9]/6+k*dl5[P%5]/4+l*dl7[P%7]/6))
    c1=np.cumsum(chi); c2=np.cumsum(chi[:n_sq.max()]**2); c3=np.cumsum(chi[:n_cu.max()]**3)
    Sp=c1[n_x-1]+0.5*c2[n_sq-1]+(1/3)*c3[np.maximum(n_cu-1,0)]
    S=c1[n_x-1]
    Ap=np.abs(Sp)**2/n_x*np.log(xs); As=np.abs(S)**2/n_x*np.log(xs)
    return float(np.mean(Ap)), float(np.mean(As))
def predicted(chi_data, conj_data, H):
    gam_pos=np.array([g for g in chi_data['zeros'] if g<=H])
    gam_neg=np.array([g for g in conj_data['zeros'] if g<=H])
    gam=np.concatenate([gam_pos,-gam_neg])
    rho=0.5+1j*gam; c=1/rho
    D=gam[:,None]-gam[None,:]
    M=np.sum(c[:,None]*np.conj(c[None,:])*I(D.ravel()).reshape(D.shape)).real
    Pdiag=float(np.sum(1/np.abs(rho)**2))
    tl=2*tail(chi_data['d'],H)
    return M, Pdiag, tl
rows=[]
for sid in range(1,21):
    z=json.load(open(f"zeros20/char_{sid:02d}.json"))
    j,k,l=z['mod630']; d=z['conductor']
    Op,Os=observed(j,k,l)
    M60,P60,tl60=predicted(z['chi'],z['conj'],60)
    M100,P100,tl100=predicted(z['chi'],z['conj'],100)
    rows.append(dict(id=sid,mod630=[j,k,l],conductor=d,obs_Sprime=Op,obs_S=Os,M60=M60,Pdiag60=P60,tail60=tl60,
                     ratio60=Op/M60,ratio60_uncorr=Os/M60,M100=M100,ratio100=Op/M100,
                     ratio_diag60=Op/P60))
    print(f"id {sid:2d} d={d:3d}  obs(S')={Op:.4f}  M60={M60:.4f} ratio60={Op/M60:.3f}  (uncorr {Os/M60:.3f})  M100={M100:.4f} ratio100={Op/M100:.3f}  Pdiag60={P60:.4f} tail60={tl60:.4f}", flush=True)
json.dump(rows,open('results20.json','w'),indent=1)
r60=np.array([r['ratio60'] for r in rows])
inside=np.sum((r60>=0.85)&(r60<=1.15))
print(f"\nPrimary: {inside} of 20 characters within [0.85, 1.15] at H=60; range {r60.min():.3f} to {r60.max():.3f}; median {np.median(r60):.3f}")
sub=[2,8,12,16,20]
conv=[abs(rows[s-1]['ratio100']-rows[s-1]['ratio60']) for s in sub]
print("Convergence (subset 2,8,12,16,20): |ratio100-ratio60| =", [round(c,3) for c in conv], "->", "PASS" if max(conv)<0.05 else "FAIL")
agree=0
for a in range(0,20,2):
    ro,rp=rows[a],rows[a+1]
    so=np.sign(rp['obs_Sprime']-ro['obs_Sprime']); sp=np.sign(rp['M60']-ro['M60'])
    agree+= (so==sp)
print(f"Within-conductor ordering: predicted order matches observed in {agree} of 10 pairs ->", "PASS" if agree>=8 else "FAIL")
