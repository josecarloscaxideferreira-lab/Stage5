import mpmath as mp, json, sys, time
from zeros2 import make, labels
mp.mp.dps=30
def L(s,q,chi): return mp.power(q,-s)*sum(chi[a]*mp.zeta(s,mp.mpf(a)/q) for a in range(1,q))
Zs=json.load(open('zeros_to_150.json')); lab={l[0]:(l[1],l[2]) for l in labels}
names=sys.argv[1].split(',')
out={}
for nm in names:
    q,m=lab[nm]; chi=make(q,m); t0=time.time(); new=[]; shifts=[]
    for g0 in [z for z in Zs[nm] if z<=100]:
        f=lambda t: L(0.5+1j*t,q,chi)
        g1=float(mp.re(mp.findroot(f, mp.mpc(g0,0), tol=1e-20, maxsteps=20)))
        new.append(g1); shifts.append(g1-g0)
    out[nm]=new
    print(f"{nm}: {len(new)} zeros, max|shift|={max(abs(s) for s in shifts):.2e}, rms shift={(sum(s*s for s in shifts)/len(shifts))**0.5:.2e}, {time.time()-t0:.0f}s", flush=True)
json.dump(out,open(f"newton_{'_'.join(names)}.json","w"))
