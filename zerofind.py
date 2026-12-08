import numpy as np
from math import gcd
from fastL import completed
dl9=np.zeros(9,int); dl5=np.zeros(5,int); dl7=np.zeros(7,int)
for k in range(6): dl9[pow(2,k,9)]=k
for k in range(4): dl5[pow(2,k,5)]=k
for k in range(6): dl7[pow(3,k,7)]=k
def primitive_vals(j,k,l):
    """primitive character of conductor d = d3*d5*d7 attached to the mod-630 character (j,k,l)."""
    d3={0:1,3:3}.get(j,9) if j!=0 else 1
    d3=1 if j==0 else (3 if j==3 else 9)
    d5=1 if k==0 else 5; d7=1 if l==0 else 7
    d=d3*d5*d7
    jp=j if d3>1 else 0; kp=k if d5>1 else 0; lp=l if d7>1 else 0
    vals=np.zeros(d,dtype=complex)
    for a in range(d):
        if gcd(a,d)==1:
            vals[a]=np.exp(2j*np.pi*(jp*dl9[a%9]/6+kp*dl5[a%5]/4+lp*dl7[a%7]/6))
    parity=0 if abs(vals[d-1]-1)<1e-9 else 1
    return d,vals,parity
def zeros_upto(d,vals,parity,H,step=0.02):
    t=np.arange(step,H+step/2,step)
    F=np.array([completed(0.5+1j*tt,vals,d,parity) for tt in t])
    A=np.abs(F)
    out=[]
    for i in range(1,len(t)-1):
        if A[i]<A[i-1] and A[i]<=A[i+1]:
            x=t[i]
            for _ in range(40):
                g=completed(0.5+1j*x,vals,d,parity)
                h=1e-6
                gp=(completed(0.5+1j*(x+h),vals,d,parity)-completed(0.5+1j*(x-h),vals,d,parity))/(2*h)
                if gp==0: break
                xn=x-np.real(g/gp)
                if abs(xn-x)<1e-12: x=xn; break
                x=xn
            if abs(x-t[i])<step and abs(x)>1e-6:
                gval=abs(completed(0.5+1j*x,vals,d,parity))
                scale=np.median(A[max(0,i-5):i+6])
                if gval<1e-7*max(scale,1e-300) or gval<1e-9:
                    if not out or abs(x-out[-1])>1e-6: out.append(float(x))
    return np.array(out)
