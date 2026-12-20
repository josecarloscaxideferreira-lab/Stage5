import numpy as np, time, math
N = 10**8
t=time.time()
s = np.ones(N+1, dtype=np.bool_); s[:2]=False
for i in range(2, int(N**0.5)+1):
    if s[i]: s[i*i::i]=False
primes = np.nonzero(s)[0]; del s
print("sieve %.1fs"%(time.time()-t))
# Check 1: pi counts
for e,exp in [(3,168),(6,78498),(7,664579),(8,5761455)]:
    c = int(np.searchsorted(primes, 10**e, side='right'))
    print(f"pi(10^{e})={c} expected {exp} {'OK' if c==exp else 'FAIL'}")
np.save("primes_1e8.npy", primes.astype(np.uint32))

# Check 2: Chebyshev bias mod 4 (pi(x;4,3) >= pi(x;4,1))
p = primes[1:]  # drop 2
r = p % 4
d = np.cumsum(np.where(r==3,1,-1))  # pi(x;4,3)-pi(x;4,1) after each prime
print("bias mod4: fraction of primes p<=1e8 where lead >=0: %.4f"%(d>=0).mean(),
      " (known ~0.9959 for logarithmic density; natural density differs)")
print("final lead at 1e8:", int(d[-1]), " min lead:", int(d.min()), " first x with lead<0:", int(p[np.argmax(d<0)]) if (d<0).any() else None)
# mod 3
r3 = p[p>3] % 3
d3 = np.cumsum(np.where(r3==2,1,-1))
print("bias mod3 (2 vs 1): fraction>=0: %.4f"%(d3>=0).mean(), "first negative at", int(p[p>3][np.argmax(d3<0)]) if (d3<0).any() else None)

# Check 3: equidistribution mod 1155 up to 1e8
m=1155
res = primes[primes>11] % m
units = [a for a in range(m) if math.gcd(a,m)==1]
cnt = np.bincount(res, minlength=m)[units]
exp = cnt.sum()/len(units)
chi2 = ((cnt-exp)**2/exp).sum()
from scipy.stats import chi2 as c2
print(f"classes={len(units)} mean count={exp:.1f} chi2={chi2:.1f} df={len(units)-1} p={c2.sf(chi2,len(units)-1):.3f}")
print("non-unit residues hit by p>11:", int(np.bincount(res,minlength=m).sum()-cnt.sum()))
