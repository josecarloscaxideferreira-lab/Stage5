import numpy as np, json
p=np.load('primes.npy').astype(np.int64)
r4=p%4
sgn=np.where(r4==3,1,np.where(r4==1,-1,0)).astype(np.int64)
cum=np.cumsum(sgn)
nz=np.nonzero(cum)[0]                   # prime indices where the race is not tied
s=np.sign(cum[nz])
flips=nz[1:][s[1:]!=s[:-1]]             # index where the nonzero leader changes
changes=p[flips]
print("total leader changes up to 1e8:", len(changes))
print("first 15:", changes[:15].tolist())
print("last 5:", changes[-5:].tolist())
first_neg=int(p[np.nonzero(cum<0)[0][0]])
print("first x with pi(x;4,3)<pi(x;4,1):", first_neg)
mult=np.arange(1000,10**8+1,1000)
idx=np.searchsorted(p,mult,side='right')-1
print("fraction of multiples of 1000 with pi(x;4,3)>pi(x;4,1):", round(float((cum[idx]>0).mean()),4))
print("fraction of multiples of 1000 with pi(x;4,3)<pi(x;4,1):", round(float((cum[idx]<0).mean()),4))
json.dump(dict(total_changes=int(len(changes)),first_changes=[int(c) for c in changes[:15]],first_neg=first_neg),open('p3_results.json','w'))
