# erdos 2026-12-05 (ours): fixed a=5/4 family at large n, in mpmath-free float64 with log-domain barycentric weights
import numpy as np, sys
from scipy.special import roots_jacobi
from numpy.polynomial import legendre as L
def I_fast(x):
    n=len(x); t,w=L.leggauss(n+3)
    # barycentric weights in log domain to avoid overflow
    diff=x[:,None]-x[None,:]; np.fill_diagonal(diff,1.0)
    loglam=-np.log(np.abs(diff)).sum(1); sgn=np.prod(np.sign(diff),1)
    lam=sgn*np.exp(loglam-loglam.max())
    D=t[:,None]-x[None,:]
    Q=lam[None,:]/D; l=Q/Q.sum(1,keepdims=True)
    return float(w@(l*l).sum(1))
def nodes(n,a): r,_=roots_jacobi(n-2,a,a); return np.sort(np.concatenate([[-1.0],r,[1.0]]))
a=float(sys.argv[1]) if len(sys.argv)>1 else 1.25
prev=None
for n in [100,200,400,800,1600,3200]:
    v=n*(2-I_fast(nodes(n,a)))
    print(n,'a=%g n(2-I)=%.8f'%(a,v), '' if prev is None else 'Richardson(1/n) %.8f'%(2*v-prev), flush=True); prev=v
