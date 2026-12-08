import numpy as np, mpmath as mp, math, time, json
N=int(1.8e8)
t0=time.time()
# odd-only sieve
s=np.ones(N//2+1,dtype=bool); s[0]=False  # index i represents 2i+1
for i in range(1,int(N**0.5)//2+1):
    if s[i]:
        p=2*i+1; s[p*p//2::p]=False
primes=np.concatenate(([2],2*np.nonzero(s)[0]+1)).astype(np.int64)
primes=primes[primes<=N]
print("sieve s",round(time.time()-t0,1),"pi(1e8)=",len(primes))
json.dump({"pi_1e8":int(len(primes))},open("sieve18.json","w"))
np.save("primes18.npy",primes.astype(np.int32))
