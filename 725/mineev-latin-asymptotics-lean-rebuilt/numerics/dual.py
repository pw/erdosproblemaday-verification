# (a) check identity (10.1): Phi(d,n)Phi(n-d,n) / [C(n,d)^{2n} C(n^2,nd)^{-1} e^{-1/2}] = e^{5/6-n/2} (n!)^{3n}/(n^2)!
# (b) duality ratio L(n,n) N_d / (L(d,n) L(n-d,n)) from exact data, N_d by my own DP.
import sys, math
from functools import lru_cache
from mpmath import mp, mpf, loggamma, exp, log, binomial
mp.dps = 60
def lf(m): return loggamma(m+1)
def logPhi(k, n): return k*lf(n) + 2*n*(lf(n)-lf(n-k)) + lf((n-k)*n) - lf(n*n) - mpf(k)/2 + mpf(k)/(3*n)
def logNasym(d, n): return 2*n*log(binomial(n, d)) - log(binomial(n*n, n*d)) - mpf(1)/2
def logX(n): return mpf(5)/6 - mpf(n)/2 + 3*n*lf(n) - lf(n*n)
worst = 0
for n in [5, 10, 37, 100, 1000]:
    for d in sorted(set([0, 1, 2, n//3, n//2, n-1, n])):
        diff = logPhi(d, n) + logPhi(n-d, n) - logNasym(d, n) - logX(n)
        worst = max(worst, abs(float(diff)))
        if n in (10, 1000): print(f"n={n} d={d} log-discrepancy={float(diff):+.3e}  (exact value should be -1/(3n)? no: 0 up to rounding)")
print("max |discrepancy| over grid:", worst)
# negative control: perturb exponent constant
print("neg control (drop k/(3n) term) n=100,d=50:", float(logPhi(50,100)-mpf(50)/300 + logPhi(50,100) - logNasym(50,100) - logX(100)))
def Nreg(n, d):  # number of n x n 0-1 matrices with all line sums d (DP over rows, sorted column deficits)
    from itertools import combinations
    @lru_cache(maxsize=None)
    def g(rows_left, cols):  # cols: sorted tuple of remaining column demands
        if rows_left == 0: return 1 if all(c == 0 for c in cols) else 0
        tot = 0
        for S in combinations(range(n), d):
            new = list(cols)
            ok = True
            for j in S:
                if new[j] == 0: ok = False; break
                new[j] -= 1
            if ok: tot += g(rows_left-1, tuple(sorted(new)))
        return tot
    return g(n, tuple([d]*n))
print("controls: N_2(4)=", Nreg(4,2), "(expect 90) N_2(6)=", Nreg(6,2), "(expect 67950) N_3(6)=", Nreg(6,3), "(expect 297200)")
fact = math.factorial
def b(a):
    return {int(l.split()[0]): int(l.split()[1]) for l in open(f"{sys.argv[1]}/b_{a}.txt") if l.strip() and not l.startswith('#')}
sq, k3, r4 = b('A002860'), b('A000186'), b('A000573')
def L(k, n):
    if k == 0: return 1
    if k == 1: return fact(n)
    if k == 2:
        d = [1, 0]
        for i in range(2, n+1): d.append((i-1)*(d[-1]+d[-2]))
        return fact(n)*d[n]
    if k == 3: return fact(n)*k3[n]
    if k == 4: return fact(n)*(n-1)*(n-2)*(n-3)*r4[n]
    if k >= n-1: return sq[n]
    raise KeyError
for (n, d) in [(5,2),(6,2),(6,3),(7,3),(8,4),(7,2)]:
    try:
        Nd = Nreg(n, d); r = mpf(sq[n])*Nd/(mpf(L(d,n))*L(n-d,n))
        print(f"n={n} d={d} N_d={Nd}  L(n,n)N_d/(L(d,n)L(n-d,n)) - 1 = {float(r-1):+.3e}")
    except KeyError: print(f"n={n} d={d}: L(n-d,n) not in my data")
