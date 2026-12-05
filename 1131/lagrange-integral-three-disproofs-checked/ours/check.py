# erdos 2026-12-05 (ours): I(x) = \int_{-1}^1 sum_k l_k(x)^2 dx for node sets; n*(2-I) for Rohan's omega_n zeros vs Lobatto, Legendre, Chebyshev
import numpy as np
from numpy.polynomial import legendre as L
def I_of(nodes):
    n=len(nodes); m=n+2
    t,w=L.leggauss(m)                      # exact for degree <= 2m-1 >= 2n-2
    # barycentric weights
    x=np.sort(nodes); lam=np.array([1/np.prod([x[j]-x[i] for i in range(n) if i!=j]) for j in range(n)])
    tot=0.0
    for ti,wi in zip(t,w):
        d=ti-x
        hit=np.abs(d)<1e-14
        if hit.any(): l=hit.astype(float)
        else: l=lam/d/np.sum(lam/d)        # l_k(ti)
        tot+=wi*np.sum(l*l)
    return tot
def omega_nodes(n):
    c=np.zeros(n+1); c[n]=1; c[n-2]=-8/9; c[n-4]=-1/9
    r=L.legroots(c); assert np.all(np.abs(r.imag)<1e-9) if np.iscomplexobj(r) else True
    return np.sort(np.real(r))
def lobatto(n):
    c=np.zeros(n); c[n-1]=1; d=L.legder(c); r=L.legroots(d); return np.sort(np.concatenate([[-1],r,[1]]))
for n in [5,6,8,10,15,20,30,40,60,80,100]:
    om=omega_nodes(n); lo=lobatto(n); lg=L.leggauss(n)[0]; ch=np.cos((2*np.arange(1,n+1)-1)*np.pi/(2*n))
    print(n, 'omega n(2-I)=%.6f'%(n*(2-I_of(om))), 'lobatto %.6f'%(n*(2-I_of(lo))), 'legendre %.2e'%(n*(2-I_of(lg))), 'cheb %.6f'%(n*(2-I_of(ch))), 'omega range [%.6f,%.6f]'%(om[0],om[-1]))
