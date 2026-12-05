# erdos 2026-12-05 (ours): 40-digit recheck of I for nodes {±1} ∪ zeros of Jacobi P^{(5/4,5/4)}_{n-2}, n=40 and 100
import mpmath as mp, numpy as np
from scipy.special import roots_jacobi
mp.mp.dps=40
a=mp.mpf(5)/4
def jac(n,x): return mp.jacobi(n,a,a,x)
for n in (40,100):
    r0,_=roots_jacobi(n-2,1.25,1.25)
    def newt(f,fp,x):
        for _ in range(60):
            d=f(x)/fp(x); x-=d
            if abs(d)<mp.mpf(10)**-38: break
        return x
    k=n-2
    xs=[newt(lambda x: jac(k,x), lambda x: (k+2*a+1)/2*mp.jacobi(k-1,a+1,a+1,x), mp.mpf(float(z))) for z in r0]
    xs=sorted([mp.mpf(-1)]+xs+[mp.mpf(1)])
    m=n+3
    # Gauss-Legendre nodes/weights in mp
    gl=[]
    for k in range(1,m+1):
        x0=mp.cos(mp.pi*(k-mp.mpf(1)/4)/(m+mp.mpf(1)/2))
        Pp=lambda x: m*(x*mp.legendre(m,x)-mp.legendre(m-1,x))/(x**2-1)
        x=x0
        for _ in range(60):
            d=mp.legendre(m,x)/Pp(x); x-=d
            if abs(d)<mp.mpf(10)**-38: break
        gl.append((x, 2/((1-x**2)*Pp(x)**2)))
    lam=[1/mp.fprod([xs[j]-xs[i] for i in range(n) if i!=j]) for j in range(n)]
    tot=mp.mpf(0)
    for (t,wt) in gl:
        q=[lam[j]/(t-xs[j]) for j in range(n)]; S=mp.fsum(q)
        tot+=wt*mp.fsum([(qj/S)**2 for qj in q])
    print(n, 'n(2-I) =', mp.nstr(n*(2-tot),15), flush=True)
