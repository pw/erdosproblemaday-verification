# erdos 2026-12-05 (ours): random multistart (no symmetry imposed); nodes = cumulative softmax gaps mapped to [-1,1] (ordered, distinct)
import numpy as np, warnings
warnings.filterwarnings('ignore')
from numpy.polynomial import legendre as L
from scipy.optimize import minimize
def I_fast(x,t,w):
    n=len(x); diff=x[:,None]-x[None,:]; np.fill_diagonal(diff,1.0)
    lam=1/np.prod(diff,1); D=t[:,None]-x[None,:]; Q=lam[None,:]/D; l=Q/Q.sum(1,keepdims=True)
    return float(w@(l*l).sum(1))
def nodes(z):                      # z has n+1 entries -> n+1 positive gaps summing to 2 + slack; nodes interior points
    g=np.exp(z-z.max()); g=g/g.sum()*2.0
    return -1.0+np.cumsum(g)[:-1]
rng=np.random.default_rng(1205)
for n in (12,20):
    t,w=L.leggauss(n+3); vals=[]
    def f(zz):
        x=nodes(zz); v=I_fast(x,t,w); return v if np.isfinite(v) else 10.0
    for s in range(30):
        z0=rng.normal(0,0.6,n+1)
        r=minimize(f, z0, method='BFGS', options={'gtol':1e-12,'maxiter':40000})
        vals.append(n*(2-r.fun))
    vals=np.array(vals); print(n,'30 random starts: max n(2-I)=%.6f median=%.6f min=%.6f  #within 1e-5 of max=%d'%(vals.max(),np.median(vals),vals.min(),(vals>vals.max()-1e-5).sum()), flush=True)
