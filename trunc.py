import numpy as np, mpmath as mp
exec(open("explicit.py").read().split("for base in")[0].replace('print("zeros up to 150:", len(zs), "(%.0fs)"%(time.time()-t))',''))
allg = np.array(zs)
base=1e5
xs = base+0.5+np.arange(0,2000)*(base*0.002)
ps = psi_grid(xs); dtrue=ps-xs
for T in [25,50,75,100,150]:
    g = allg[allg.imag<=T] if False else np.array([z for z in zs if z.imag<=T])
    s=np.zeros(len(xs))
    for r in g: s+=2*np.real(np.exp(r*np.log(xs))/r)
    model = -s - np.log(2*np.pi) - 0.5*np.log(1-xs**-2)
    print(f"T={T:3d} zeros={len(g):3d} corr={np.corrcoef(dtrue,model)[0,1]:.3f} rms resid={np.sqrt(np.mean((dtrue-model)**2)):.1f}")
