# erdos 2026-12-05 (ours): local minimiser of I(x_1..x_n), symmetric nodes, started from Sean's and omega families; prints n(2-I)
import numpy as np, sys
from numpy.polynomial import legendre as L, chebyshev as C
from scipy.optimize import minimize
exec(open('check.py').read().split('for n in')[0])
def cheb_sean(n):
    c=np.zeros(n+1); c[n]=1; c[n-2]=-1/6; return np.sort(np.real(C.chebroots(c)))
def I_fast(x):
    n=len(x); t,w=Lg[n]
    D=t[:,None]-x[None,:]
    lam=1/np.array([np.prod(np.delete(x[j]-x,j)) for j in range(n)])
    Q=lam[None,:]/D; l=Q/Q.sum(1,keepdims=True)
    return float(w@(l*l).sum(1))
Lg={}
for n in map(int,sys.argv[1:]):
    Lg[n]=L.leggauss(n+3)
    def f(y):  # y = arctanh of the positive half; symmetric set
        h=np.tanh(y); x=np.sort(np.concatenate([-h,h] if n%2==0 else [-h,[0.0],h])); return I_fast(x)
    best=0
    for fam in (cheb_sean, omega_nodes):
        x=fam(n); h=np.sort(x[x>1e-12]); h=np.clip(h,0,1-1e-9)
        r=minimize(f, np.arctanh(h), method='BFGS', options={'maxiter':20000,'gtol':1e-12})
        v=n*(2-r.fun); best=max(best,v); print(n, fam.__name__, 'start %.6f'%(n*(2-I_fast(np.clip(x,-1+1e-9,1-1e-9)))), '-> opt %.6f'%v, 'max|x| %.8f'%np.tanh(r.x).max(), flush=True)
    print(n,'BEST n(2-I) %.6f'%best, flush=True)
