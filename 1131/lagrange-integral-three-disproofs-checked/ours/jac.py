# erdos 2026-12-05 (ours): nodes = {-1,1} U zeros of Jacobi P^{(a,a)}_{n-2}; scan a; compare with the local optimum
import numpy as np
from scipy.special import roots_jacobi
from scipy.optimize import minimize_scalar
from numpy.polynomial import legendre as L
def I_fast(x):
    n=len(x); t,w=L.leggauss(n+3)
    D=t[:,None]-x[None,:]
    lam=1/np.array([np.prod(np.delete(x[j]-x,j)) for j in range(n)])
    Q=lam[None,:]/D; l=Q/Q.sum(1,keepdims=True)
    return float(w@(l*l).sum(1))
def nodes(n,a): r,_=roots_jacobi(n-2,a,a); return np.sort(np.concatenate([[-1.0],r,[1.0]]))
for n in [20,40,80,120,200]:
    r=minimize_scalar(lambda a: I_fast(nodes(n,a)), bounds=(-0.9,3), method='bounded', options={'xatol':1e-6})
    print(n,'best a=%.5f'%r.x,'n(2-I)=%.6f'%(n*(2-r.fun)),' lobatto(a=1) %.6f'%(n*(2-I_fast(nodes(n,1.0)))))
