import numpy as np, mpmath as mp, time, math
mp.mp.dps = 15
primes = np.load("primes_1e8.npy").astype(np.int64)
lp = np.log(primes.astype(float))

def make_chi(q, table):  # table: dict residue->value
    return lambda n: table.get(n % q, 0)
chars = {
 "chi_-4 (odd, mod 4)": (4, 1, {1:1,3:-1}),
 "chi_5 (even, mod 5)": (5, 0, {1:1,4:1,2:-1,3:-1}),
}
def Lam(t, q, a, tab):
    s = mp.mpf(1)/2 + 1j*t
    vals = [tab.get(k,0) for k in range(q)]
    L = mp.dirichlet(s, vals)
    val = (q/mp.pi)**((s+a)/2) * mp.gamma((s+a)/2) * L
    return val
def find_zeros(q,a,tab,T=150,step=0.05):
    ts = np.arange(0.5, T, step); out=[]
    prev=None
    # real-valued on the line (root number 1): rotate by phase from first value
    f = lambda t: mp.re(Lam(t,q,a,tab))
    imag_check = abs(mp.im(Lam(10.0,q,a,tab)))/abs(Lam(10.0,q,a,tab))
    print("  imag/abs at t=10:", float(imag_check))
    pv=f(ts[0])
    for i in range(1,len(ts)):
        v=f(ts[i])
        if pv*v<0:
            out.append(float(mp.findroot(f,(ts[i-1],ts[i]),solver='anderson')))
        pv=v
    return np.array(out)

def psi_chi(xs, q, tab):
    res=[]
    chi_p = np.array([tab.get(int(p)%q,0) for p in primes[:6_000_000]])
    for x in xs:
        tot=0.0; k=1
        while 2**k<=x:
            r=int(round(x**(1.0/k)))
            while r**k>x: r-=1
            idx=np.searchsorted(primes,r,side='right')
            idx=min(idx,len(chi_p))
            ck = np.array([tab.get(pow(int(p),k,q) ,0) for p in primes[:idx]]) if idx<50000 else \
                 (chi_p[:idx] if k==1 else np.array([tab.get(pow(int(p),k,q),0) for p in primes[:idx]]))
            tot += (ck*lp[:idx]).sum(); k+=1
        res.append(tot)
    return np.array(res)

for name,(q,a,tab) in chars.items():
    t0=time.time(); print(name)
    z = find_zeros(q,a,tab)
    print("  zeros found up to 150:", len(z), "first 3:", np.round(z[:3],4), "(%.0fs)"%(time.time()-t0))
    for base in [1e3,1e4,1e5]:
        xs = base+0.5+np.arange(0,1000)*(base*0.004)
        ps = psi_chi(xs,q,tab)
        # explicit formula for real chi: psi(x,chi) ~ -sum over rho=1/2+i g (both signs) x^rho/rho
        zsum = np.zeros(len(xs))
        for g in z:
            rho = 0.5+1j*g
            zsum += -2*np.real(np.exp(rho*np.log(xs))/rho)
        corr=np.corrcoef(ps,zsum)[0,1]
        print(f"  x in [{xs[0]:.0f},{xs[-1]:.0f}]: corr(psi(x,chi), zero model)={corr:.3f}  rms psi={ps.std():.1f}  rms resid={np.sqrt(np.mean((ps-zsum)**2)):.1f}")
