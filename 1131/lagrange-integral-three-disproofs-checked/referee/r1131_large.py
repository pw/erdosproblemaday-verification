# Seat R: n(2-I) for Rohan's omega_n at large n (float64), nodes by brentq between zeros of P_{n-1} (Step-1 brackets).
import numpy as np
from scipy.special import roots_legendre, eval_legendre, roots_jacobi
from scipy.optimize import brentq
from numpy.polynomial import legendre as L
def I_fast(x):
    n=len(x); t,w=L.leggauss(n+3)
    diff=x[:,None]-x[None,:]; np.fill_diagonal(diff,1.0)
    loglam=-np.log(np.abs(diff)).sum(1); sgn=np.prod(np.sign(diff),1)
    lam=sgn*np.exp(loglam-loglam.max())
    Q=lam[None,:]/(t[:,None]-x[None,:]); l=Q/Q.sum(1,keepdims=True)
    return float(w@(l*l).sum(1))
def om(n,b,x): return eval_legendre(n,x)+(b-1)*eval_legendre(n-2,x)-b*eval_legendre(n-4,x)
def nodes(n,b):
    y,_=roots_legendre(n-1); y=np.sort(y)
    xs=[brentq(lambda t: om(n,b,t),a,c,xtol=1e-15,rtol=1e-15) for a,c in zip(y[:-1],y[1:])]
    return np.array([-1.0]+xs+[1.0])
b=1/9; c=3-73/24*np.arctan(0.75); prev=None
# positive control: Lobatto (b=0) must give n(2-I)=2n/(2n-1)
for n in [100,400]:
    v=n*(2-I_fast(nodes(n,0.0))); print('control Lobatto n=%d n(2-I)=%.10f exact %.10f'%(n,v,2*n/(2*n-1)))
# negative control: GBY family X_n(5/4) must give ~1.0942, NOT Rohan's constant
r,_=roots_jacobi(398,1.25,1.25); print('control X_n(5/4) n=400 n(2-I)=%.6f'%(400*(2-I_fast(np.sort(np.r_[-1,r,1])))))
for n in [100,200,400,800,1600,3200]:
    v=n*(2-I_fast(nodes(n,b)))
    print('n=%5d n(2-I)=%.8f %s  claimed limit c(1/9)=%.8f'%(n,v,'' if prev is None else 'Richardson %.8f'%(2*v-prev),c),flush=True); prev=v
