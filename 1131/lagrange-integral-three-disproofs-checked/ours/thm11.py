# erdos 2026-12-05 (ours): numerical test of Gill–Bu–Yi Theorem 1.1, I(X_n(α)) = 2 - c(α)/n + o(1/n),
# c(α) = 2Γ(α)Γ(5/2-α)/(Γ(2-α)Γ(α-1/2)), X_n(α) = {±1} ∪ zeros of P^{(α,α)}_{n-2}. Float64 barycentric, n+3-point Gauss-Legendre (exact).
import numpy as np, sys
from scipy.special import roots_jacobi, gamma
from numpy.polynomial import legendre as L
def I_fast(x):
    n=len(x); t,w=L.leggauss(n+3)
    diff=x[:,None]-x[None,:]; np.fill_diagonal(diff,1.0)
    loglam=-np.log(np.abs(diff)).sum(1); sgn=np.prod(np.sign(diff),1)
    lam=sgn*np.exp(loglam-loglam.max()); D=t[:,None]-x[None,:]
    Q=lam[None,:]/D; l=Q/Q.sum(1,keepdims=True); return float(w@(l*l).sum(1))
def X(n,a): r,_=roots_jacobi(n-2,a,a); return np.sort(np.concatenate([[-1.0],r,[1.0]]))
c=lambda a: 2*gamma(a)*gamma(2.5-a)/(gamma(2-a)*gamma(a-0.5))
for a in map(float,sys.argv[1:]):
    v={n: n*(2-I_fast(X(n,a))) for n in (100,200,400)}
    r1={n:2*v[n]-v[n//2] for n in (200,400)}; r2=(4*r1[400]-r1[200])/3
    print('alpha=%-5g n(2-I): n=100 %.8f n=200 %.8f n=400 %.8f | Richardson2 %.8f | GBY c(alpha) %.8f | diff %.1e'%(a,v[100],v[200],v[400],r2,c(a),r2-c(a)), flush=True)
