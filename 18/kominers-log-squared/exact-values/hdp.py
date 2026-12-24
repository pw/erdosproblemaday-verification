# h(N) = max over 1<=m<=N of the least number of DISTINCT divisors of N summing to m (0/1 knapsack, min count)
import numpy as np, math, sys
def divisors(N):
    ds=[1]
    for p in range(2,N+1):
        if N%p==0 and all(p%q for q in range(2,int(p**.5)+1)):
            e=0; M=N
            while M%p==0: M//=p; e+=1
            ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)
def h(N):
    INF=255
    best=np.full(N+1,INF,dtype=np.uint8); best[0]=0
    for d in sorted(divisors(N),reverse=True):   # each divisor used at most once: update from a copy
        cand=best[:-d]+1
        np.minimum(best[d:],np.where(best[:-d]==INF,INF,cand).astype(np.uint8),out=best[d:])
    assert best[1:].max()<INF
    return int(best[1:].max())
# controls from Formal Conjectures: h(1)=1? (N=1: only m=1), h(2)=1, h(6)=2, h(12)=3, h(56)=5, h(7200)=6
for N,want in [(2,1),(6,2),(12,3),(56,5),(7200,6)]:
    got=h(N); print('control h(%d)=%d want %d %s'%(N,got,want,'OK' if got==want else 'FAIL'))
# negative control: non-practical N=10 has m (4) with no representation -> assertion must fire
try: h(10); print('NEG CONTROL FAILED (h(10) should be undefined)')
except AssertionError: print('neg control OK: 10 is not practical')
nmax=int(sys.argv[1])
for n in range(2,nmax+1):
    N=math.factorial(n); print('n=%d h(n!)=%d'%(n,h(N)),flush=True)
