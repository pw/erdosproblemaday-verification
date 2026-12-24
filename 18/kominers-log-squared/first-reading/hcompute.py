# Exact h(N) = max_{1<=t<=N} least number of DISTINCT divisors of N summing to t (0/1 knapsack, min count).
import numpy as np, sys, math
from sympy import primerange, divisors
def h(N):
    ds=divisors(N)
    INF=255
    dp=np.full(N+1,INF,dtype=np.uint8); dp[0]=0
    for d in sorted(ds, reverse=True):
        # 0/1: new[t] = min(old[t], old[t-d]+1); numpy RHS uses old copy
        cand=dp[:N+1-d]+np.uint8(1)
        np.minimum(dp[d:], np.where(dp[:N+1-d]==INF, INF, cand).astype(np.uint8), out=dp[d:])
    m=int(dp[1:].max())
    return m, int(np.argmax(dp[1:])+1)
# controls from FC 18.lean: h(1)=1,h(2)=1,h(6)=2,h(12)=3
for N,exp in [(2,1),(6,2),(12,3)]:
    assert h(N)[0]==exp, (N,h(N))
# negative control: 10 is not practical (4 is not a sum of distinct divisors of 10) -> INF
assert h(10)[0]==255
print("controls ok")
nmax=int(sys.argv[1])
for n in range(2,nmax+1):
    F=math.factorial(n); P=math.prod(primerange(2,n+1)); Lc=math.lcm(*range(1,n+1))
    row=[n]
    for N in (F,Lc,P):
        if N<=6*10**7: row.append(h(N))
        else: row.append(None)
    print(row, "(log n)^2=%.2f"%(math.log(n)**2), flush=True)
