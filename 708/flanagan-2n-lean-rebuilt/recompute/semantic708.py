# Semantic sanity: rowAt values b <= Sm(r,s,s+N) <= u for sampled windows; f = Fr, g = Gr exactly.
import random
from fractions import Fraction as F
L = 400; SMAX = 200000
def isp(x):
    if x < 2: return False
    d = 2
    while d*d <= x:
        if x % d == 0: return False
        d += 1
    return True
def vfac(m):
    out = {}; d = 2
    while d*d <= m:
        while m % d == 0: out[d] = out.get(d,0)+1; m //= d
        d += 1
    if m > 1: out[m] = out.get(m,0)+1
    return out
def w(r, m): return F(1, 2**sum(e for q,e in vfac(m).items() if q < r))
def ilog(r,N):
    j=0;q=r
    while q<=N: j+=1;q*=r
    return j
b=[F(N) for N in range(L+1)]; u=list(b); f=list(b); g=[F(0)]+[F(1)]*L
half=[F(1,2**j) for j in range(40)]
random.seed(1); bad=0; tests=0
for r in range(2, 60):
    if not isp(r): continue
    for N in random.sample(range(1, L+1), 12):
        Fr = sum(w(r,m) for m in range(1,N+1))
        Gr = sum(w(r,m) for m in range(1,N+1) if all(q<r for q in vfac(m)))
        if Fr != f[N] or Gr != g[N]: bad += 1; print("FG mismatch", r, N)
        for s in random.sample(range(0, SMAX), 4):
            S = sum(w(r,m) for m in range(s+1, s+N+1)); tests += 1
            if not (b[N] <= S <= u[N]): bad += 1; print("bound fail", r, N, s, float(b[N]), float(S), float(u[N]))
    nb,nu,nf,ng=list(b),list(u),list(f),list(g)
    for N in range(L+1):
        k=ilog(r,N)
        nb[N]=max(F(0), b[N]-sum(half[j]*u[(N+r**j-1)//r**j] for j in range(1,k+1))-half[k])
        nu[N]=u[N]-sum(half[j]*b[N//r**j] for j in range(1,k+1))
        nf[N]=f[N]-sum(half[j]*f[N//r**j] for j in range(1,k+1))
        ng[N]=g[N]+sum(half[j]*g[N//r**j] for j in range(1,k+1))
    b,u,f,g=nb,nu,nf,ng
print("semantic: window tests", tests, "failures", bad)
