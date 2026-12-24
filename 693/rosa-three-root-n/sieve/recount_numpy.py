# Independent recount of G_2(n): largest gap between consecutive integers in [n, n^2]
# having a divisor d with n < d < 2n. Main-seat check, separate from DR1's gap.c.
import numpy as np, sys
lo, hi = int(sys.argv[1]), int(sys.argv[2])
out=[]
for n in range(lo, hi+1):
    N=n*n
    mark=np.zeros(N+1,dtype=bool)
    for d in range(n+1,2*n):
        mark[d:N+1:d]=True
    idx=np.flatnonzero(mark)
    g=int(np.diff(idx).max())
    out.append((n,g))
    print(n,g,round(g/n**0.5,4),flush=True)
