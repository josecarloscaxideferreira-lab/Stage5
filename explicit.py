import numpy as np, mpmath as mp, time
mp.mp.dps = 20
t=time.time()
zs=[]; n=1
while True:
    z = mp.zetazero(n); 
    if z.imag>150: break
    zs.append(complex(z)); n+=1
print("zeros up to 150:", len(zs), "(%.0fs)"%(time.time()-t))
g = np.array(zs)
primes = np.load("primes_1e8.npy").astype(np.int64)
# psi(x) on a grid via prime powers
def psi_grid(xs):
    out=[]
    lp = np.log(primes.astype(float))
    for x in xs:
        tot=0.0
        k=1
        while 2**k<=x:
            r = int(round(x**(1.0/k)))
            while r**k> x: r-=1
            idx = np.searchsorted(primes, r, side='right')
            tot += lp[:idx].sum(); k+=1
        out.append(tot)
    return np.array(out)
def zero_sum(xs):
    xs=np.asarray(xs,float)
    s = np.zeros(len(xs))
    for r in g:
        s += 2*np.real(np.exp(r*np.log(xs))/r)   # pair rho, conj(rho)
    return xs - s - np.log(2*np.pi) - 0.5*np.log(1-xs**-2)
for base in [1e3, 1e4, 1e5, 1e6]:
    xs = base + 0.5 + np.arange(0, 2000)*(base*0.002)  # spread over [base, 3*base]
    ps = psi_grid(xs); zsum = zero_sum(xs)
    d_true = ps - xs; d_model = zsum - xs
    corr = np.corrcoef(d_true, d_model)[0,1]
    print(f"x in [{xs[0]:.0f},{xs[-1]:.0f}]: corr(psi-x, zero model)={corr:.3f}  rms(psi-x)={d_true.std():.1f}  rms resid={np.sqrt(np.mean((d_true-d_model)**2)):.1f}")
