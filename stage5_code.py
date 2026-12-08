# Stage 5 analysis code, modulus 1155 = 3*5*7*11. Frozen before any prediction is computed (protocol B1).
import numpy as np, math
from math import gcd, factorial
from scipy.special import bernoulli, loggamma
from scipy.integrate import quad
N_TERMS = 150          # Euler-Maclaurin terms for |t| <= 150
K_BERN = 12
_B = bernoulli(2*K_BERN+2)
dl3 = np.zeros(3,int);  [dl3.__setitem__(pow(2,k,3), k) for k in range(2)]
dl5 = np.zeros(5,int);  [dl5.__setitem__(pow(2,k,5), k) for k in range(4)]
dl7 = np.zeros(7,int);  [dl7.__setitem__(pow(3,k,7), k) for k in range(6)]
dl11= np.zeros(11,int); [dl11.__setitem__(pow(2,k,11), k) for k in range(10)]

def hurwitz_vec(s, q, N=N_TERMS, K=K_BERN):
    n=np.arange(N); x=n[None,:]+q[:,None]
    S=np.sum(np.exp(-s*np.log(x)),axis=1)
    Nq=N+q; lN=np.log(Nq)
    S=S+np.exp((1-s)*lN)/(s-1)+0.5*np.exp(-s*lN)
    P=s+0j
    for k in range(1,K+1):
        if k>1: P=P*(s+2*k-3)*(s+2*k-2)
        S=S+(_B[2*k]/factorial(2*k))*P*np.exp((-s-2*k+1)*lN)
    return S

def L_prim(s, vals, d):
    a=np.arange(1,d); ca=vals[1:d]; nz=np.abs(ca)>0
    z=hurwitz_vec(s, a[nz]/d)
    return np.exp(-s*np.log(d))*np.sum(ca[nz]*z)

def completed(s, vals, d, parity):
    return np.exp(((s+parity)/2)*np.log(d/np.pi)+loggamma((s+parity)/2))*L_prim(s,vals,d)

def conductor(j3,k5,l7,e11):
    return (3 if j3 else 1)*(5 if k5 else 1)*(7 if l7 else 1)*(11 if e11 else 1)

def primitive_vals(j3,k5,l7,e11):
    d=conductor(j3,k5,l7,e11)
    vals=np.zeros(d,dtype=complex)
    for a in range(d):
        if gcd(a,d)!=1: continue
        ph=0.0
        if j3: ph+=j3*dl3[a%3]/2
        if k5: ph+=k5*dl5[a%5]/4
        if l7: ph+=l7*dl7[a%7]/6
        if e11: ph+=e11*dl11[a%11]/10
        vals[a]=np.exp(2j*np.pi*ph)
    parity=0 if abs(vals[d-1]-1)<1e-9 else 1
    return d,vals,parity

def zeros_upto(d,vals,parity,H,step=0.02):
    t=np.arange(step,H+step/2,step)
    F=np.array([completed(0.5+1j*tt,vals,d,parity) for tt in t]); A=np.abs(F); out=[]
    for i in range(1,len(t)-1):
        if A[i]<A[i-1] and A[i]<=A[i+1]:
            x=t[i]
            for _ in range(40):
                g=completed(0.5+1j*x,vals,d,parity); h=1e-6
                gp=(completed(0.5+1j*(x+h),vals,d,parity)-completed(0.5+1j*(x-h),vals,d,parity))/(2*h)
                if gp==0: break
                xn=x-np.real(g/gp)
                if abs(xn-x)<1e-12: x=xn; break
                x=xn
            if abs(x-t[i])<step and abs(x)>1e-6:
                gval=abs(completed(0.5+1j*x,vals,d,parity)); scale=np.median(A[max(0,i-5):i+6])
                if gval<1e-7*max(scale,1e-300) or gval<1e-9:
                    if not out or abs(x-out[-1])>1e-6: out.append(float(x))
    return np.array(out)

def N_formula(d,a,T):
    return (1/np.pi)*((T/2)*np.log(d/np.pi)+np.imag(loggamma((a+0.5+1j*T)/2)))

# ---- sample (frozen rule, no prime or zero data used) ----
CLASSES=[5,11,21,35,55,77,105,165,385,1155]
def class_members():
    mem={d:[] for d in CLASSES}
    for j3 in (0,1):
        for k5 in range(4):
            for l7 in range(6):
                for e11 in range(10):
                    if (j3,k5,l7,e11)==(0,0,0,0): continue
                    d=conductor(j3,k5,l7,e11)
                    if d in mem: mem[d].append((j3,k5,l7,e11))
    return mem
def draw_sample(seed=20261208):
    rng=np.random.default_rng(seed); mem=class_members(); sample=[]
    for d in CLASSES:
        m=sorted(mem[d]); idx=rng.choice(len(m),2,replace=False)
        sample.append((d,[m[idx[0]],m[idx[1]]]))
    return sample
