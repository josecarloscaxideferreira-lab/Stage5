# Generates all primes <= 1.8e8 (needed by the observed-statistic script), verifies them, and writes data/primes_1p8e8.npy.
import numpy as np, random, os
N=int(1.8e8)
s=np.ones(N//2+1,dtype=bool); s[0]=False
for i in range(1,int(N**0.5)//2+1):
    if s[i]:
        p=2*i+1; s[p*p//2::p]=False
primes=np.concatenate(([2],2*np.nonzero(s)[0]+1)).astype(np.int64); primes=primes[primes<=N]
def is_prime_mr(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d,r=n-1,0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
expected={1000:168,10**6:78498,10**7:664579,10**8:5761455}
for x,v in expected.items():
    got=int(np.sum(primes<=x)); assert got==v,(x,got,v)
assert len(primes)==10030385, len(primes)
pset=set(primes.tolist()); rng=random.Random(1)
sample=[rng.randrange(2,N+1) for _ in range(20000)]+list(range(N-500,N+1))
bad=[n for n in sample if is_prime_mr(n)!=(n in pset)]
assert not bad, bad[:5]
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'primes_1p8e8.npy')
np.save(out,primes.astype(np.int32))
print(f"verified: pi(1e3)=168, pi(1e6)=78498, pi(1e7)=664579, pi(1e8)=5761455, total {len(primes)}; Miller-Rabin agreement on {len(sample)} integers; wrote {out}")
