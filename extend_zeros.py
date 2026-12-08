import sys,json,time
from zeros2 import *
mp.dps=20
idx=int(sys.argv[1]); A=float(sys.argv[2]); B=float(sys.argv[3]); name,q,m=labels[idx]
ch=make(q,m); par=0 if abs(ch[q-1]-1)<1e-10 else 1
def F(t):
    s=mpc(0.5,t); return (q/pi)**((s+par)/2)*gamma((s+par)/2)*dirichlet(s,ch)
phi=arg(F(mpf(3))); Z=lambda t:(expj(-phi)*F(t)).real
step=mpf('0.025'); t=mpf(A); prev=Z(t); tp=t; brk=[]
while t<B:
    t+=step; cur=Z(t)
    if prev*cur<0: brk.append((tp,t,prev))
    prev=cur; tp=t
out=[]
for a,b,fa in brk:
    for _ in range(42):
        c=(a+b)/2; fc=Z(c)
        if fa*fc<=0: b=c
        else: a,fa=c,fc
    out.append(float((a+b)/2))
fn=f"ext_{idx}_{int(A)}.json"; json.dump(out,open(fn,"w")); print(name,A,B,len(out))
