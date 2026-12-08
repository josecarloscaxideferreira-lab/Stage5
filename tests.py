import numpy as np, mpmath as mp, math, json
mp.mp.dps=30
p=np.load('primes.npy').astype(np.int64)
N=10**8
ck=[10**k for k in range(3,9)]
res={}
# ---------- P1: li vs pi ----------
rows=[]
for x in ck:
    pi=int(np.searchsorted(p,x,side='right'))
    li=float(mp.li(x))
    rows.append((x,pi,li,li-pi,(li-pi)/pi, pi/(x/math.log(x))))
print("P1  x        pi(x)        li(x)        li-pi    rel.err   baseline pi/(x/logx)")
for x,pi,li,d,r,b in rows: print(f"{x:>9.0e} {pi:>10d} {li:>14.1f} {d:>9.1f} {100*r:>8.4f}%  {b:.4f}")
res['P1']=[dict(x=x,pi=pi,li=li,rel_err=r) for x,pi,li,d,r,b in rows]
p1_pass = all(d>0 for _,_,_,d,_,_ in rows) and abs(rows[-1][4])<0.002
print("P1 pass:",p1_pass)
# ---------- P2: twin primes ----------
C2=mp.mpf('0.6601618158468695739278')
gaps=np.diff(p)
twin_low=p[:-1][gaps==2]           # lower member of each twin pair
print("\nP2  x        pi2(x)     predicted(HL)   ratio    baseline x/log^2x ratio")
def li2(x): return mp.quad(lambda t: 1/mp.log(t)**2, [2, x])
p2rows=[]
for x in ck:
    pi2=int(np.searchsorted(twin_low,x-2,side='right'))  # pairs (q,q+2) with q+2<=x
    pred=2*C2*li2(x)
    r=pi2/pred
    base=pi2/(x/math.log(x)**2)
    p2rows.append((x,pi2,float(pred),float(r),float(base)))
    print(f"{x:>9.0e} {pi2:>10d} {float(pred):>14.1f}   {float(r):.4f}   {float(base):.4f}")
res['P2']=[dict(x=x,pi2=a,pred=b,ratio=c) for x,a,b,c,_ in p2rows]
p2_pass = all(abs(c-1)<0.02 for x,_,_,c,_ in p2rows if x>=10**6)
print("P2 pass (x>=1e6 within 2%):",p2_pass)
# ---------- P3: prime race mod 4 ----------
r4=p%4
sgn=np.where(r4==3,1,np.where(r4==1,-1,0)).astype(np.int64)
cum=np.cumsum(sgn)                      # pi(x;4,3)-pi(x;4,1) just after each prime
nz=cum!=0
prev=np.concatenate(([0],np.sign(cum)[:-1]))
lead_change_idx=np.nonzero(nz & (np.sign(cum)!=prev) & (prev!=0))[0]
changes=p[lead_change_idx]
print("\nP3  first lead changes (x where sign of pi(x;4,3)-pi(x;4,1) flips):")
print(" ", changes[:15].tolist(), "... total up to 1e8:", len(changes))
# first x where pi(x;4,3) < pi(x;4,1) (first sign change from + to -)
first_neg=p[np.nonzero(cum<0)[0][0]]
print("  first x with pi(x;4,3) < pi(x;4,1):", int(first_neg))
# fraction of checkpoints (multiples of 1000 up to 1e8) where ≡3 leads
mult=np.arange(1000,N+1,1000)
idx=np.searchsorted(p,mult,side='right')-1
lead3=(cum[idx]>0).mean()
print("  fraction of multiples of 1000 up to 1e8 where pi(x;4,3)>pi(x;4,1):", round(float(lead3),4))
res['P3']=dict(first_changes=[int(c) for c in changes[:15]], total_changes=int(len(changes)),
               first_neg=int(first_neg), lead3_fraction=float(lead3))
p3_pass = (changes[0]==26861) if len(changes) else False
print("P3 first-change check (26861):", bool(changes[0]==26861), "| lead>90%:", bool(lead3>0.9))
json.dump(res,open('results.json','w'),indent=1,default=float)
