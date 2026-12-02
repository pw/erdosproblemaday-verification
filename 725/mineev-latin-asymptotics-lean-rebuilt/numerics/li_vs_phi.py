# Cross-check against Li (arXiv:2608.01671, Lean-verified): log(L/A~) = O(k^2/n^2) for k=o(n),
# A~ = (n!)^k ((n)_k/n^k)^n exp{[n(H_n - H_{n-k}) - k]/2}.  So log(Phi/A~) must be O(k^2/n^2) too.
from mpmath import mp, mpf, loggamma, log, psi, euler
mp.dps = 40
def lf(m): return loggamma(m+1)
def H(m): return psi(0, m+1) + euler
def logPhi(k, n): return k*lf(n) + 2*n*(lf(n)-lf(n-k)) + lf((n-k)*n) - lf(n*n) - mpf(k)/2 + mpf(k)/(3*n)
def logLi(k, n): return k*lf(n) + n*(lf(n)-lf(n-k)-k*log(n)) + (n*(H(n)-H(n-k)) - k)/2
for n in [10**3, 10**4, 10**5, 10**6, 10**7]:
    row = []
    for k in [int(n**0.5), int(n**0.8), int(n/log(n)), n//10, n//3]:
        v = logPhi(k, n) - logLi(k, n)
        row.append(f"k={k}: {float(v):+.2e} (/(k/n)^2={float(v/(mpf(k)/n)**2):+.3f})")
    print(f"n={n}: " + "  ".join(row))
# control: exact L for k=2,3 at n=200 vs Li
import math
d=[1,0]
for i in range(2,201): d.append((i-1)*(d[-1]+d[-2]))
print("control k=2 n=200 log(L/A~) =", float(log(mpf(math.factorial(200)*d[200])) - logLi(2,200)))
