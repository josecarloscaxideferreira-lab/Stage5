import numpy as np
from scipy.special import bernoulli, loggamma
from math import factorial
_B=bernoulli(40)
def hurwitz_vec(s, q, N=100, K=12):
    """zeta(s, q) for an array of shifts q in (0,1], Euler-Maclaurin with N terms."""
    n=np.arange(N)
    x=n[None,:]+q[:,None]
    S=np.sum(np.exp(-s*np.log(x)),axis=1)
    Nq=N+q
    lN=np.log(Nq)
    S=S+np.exp((1-s)*lN)/(s-1)+0.5*np.exp(-s*lN)
    P=s+0j
    for k in range(1,K+1):
        if k>1:
            P=P*(s+2*k-3)*(s+2*k-2)
        S=S+(_B[2*k]/factorial(2*k))*P*np.exp((-s-2*k+1)*lN)
    return S
def L_prim(s, chi_vals, d):
    """L(s,chi) = d^{-s} sum_a chi(a) zeta(s,a/d) for a primitive character given by chi_vals[a], a=0..d-1."""
    a=np.arange(1,d)
    ca=chi_vals[1:d]
    nz=np.abs(ca)>0
    z=hurwitz_vec(s, a[nz]/d)
    return np.exp(-s*np.log(d))*np.sum(ca[nz]*z)
def completed(s, chi_vals, d, parity):
    return np.exp(((s+parity)/2)*np.log(d/np.pi)+loggamma((s+parity)/2))*L_prim(s,chi_vals,d)
