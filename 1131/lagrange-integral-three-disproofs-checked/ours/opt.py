# erdos 2026-12-05 (ours): compare node families and a local numerical minimiser of I on n points
import numpy as np
from numpy.polynomial import legendre as L, chebyshev as C
from scipy.optimize import minimize
exec(open('check.py').read().split('for n in')[0])
def cheb_sean(n):   # roots of T_n - (1/6) T_{n-2}  (seanm27lol's family, N+1=n)
    c=np.zeros(n+1); c[n]=1; c[n-2]=-1/6; r=C.chebroots(c); return np.sort(np.real(r))
def I_vec(y):       # symmetric parametrisation: nodes = interior y in (-1,1) plus endpoints? keep general
    return I_of(np.tanh(y))
for n in [10,20,40,80,160]:
    s=cheb_sean(n); om=omega_nodes(n)
    print(n,'sean T_n-T_{n-2}/6: n(2-I)=%.6f'%(n*(2-I_of(s))),'range[%.4f,%.4f]'%(s[0],s[-1]),' omega %.6f'%(n*(2-I_of(om))))
for n in [10,20,30]:
    x0=np.arctanh(np.clip(omega_nodes(n),-1+1e-12,1-1e-12)*0.999999)
    best=None
    for start in [omega_nodes(n)*0.9999999, cheb_sean(n)*0.9999999]:
        r=minimize(lambda y: I_of(np.tanh(y)), np.arctanh(start), method='L-BFGS-B', options={'maxiter':3000})
        v=n*(2-r.fun); best=v if best is None else max(best,v)
    print(n,'local-opt n(2-I) >= %.6f'%best)
