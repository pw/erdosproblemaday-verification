# Independent numeric check of Phi(k,n) vs exact Latin rectangle counts.
import sys, math
from mpmath import mp, mpf, loggamma, exp, log
mp.dps = 50
D = sys.argv[1]  # dir with b-files
def bfile(a):
    out = {}
    for line in open(f"{D}/b_{a}.txt"):
        if line.startswith('#') or not line.strip(): continue
        i, v = line.split()[:2]; out[int(i)] = int(v)
    return out
def lf(m): return loggamma(m + 1)
def logPhi(k, n, corr=True):
    v = k*lf(n) + 2*n*(lf(n) - lf(n-k)) + lf((n-k)*n) - lf(n*n)
    if corr: v += -mpf(k)/2 + mpf(k)/(3*n)
    return v
def logGM(k, n):  # Godsil-McKay: (n!)^k ((n)_k/n^k)^n (1-k/n)^(-n/2) e^(-k/2)
    return k*lf(n) + n*(lf(n)-lf(n-k) - k*log(n)) - mpf(n)/2*log(1-mpf(k)/n) - mpf(k)/2
def logL(x): return log(mpf(x))
fact = math.factorial
# exact families
sq = bfile('A002860')                      # L(n,n)
k3 = bfile('A000186')                      # L(3,n) = n! * a(n)
r4 = bfile('A000573')                      # reduced 4xn: L(4,n) = n!(n-1)(n-2)(n-3) a(n)
r3 = bfile('A001623')                      # reduced 3xn
def der(n):
    d = [1, 0]
    for i in range(2, n+1): d.append((i-1)*(d[-1]+d[-2]))
    return d[n]
# controls: brute force small cases by my own enumeration
import itertools
def brute(k, n):
    perms = list(itertools.permutations(range(n)))
    cnt = 0
    def rec(rows):
        nonlocal cnt
        if len(rows) == k: cnt += 1; return
        for p in perms:
            if all(p[j] != r[j] for r in rows for j in range(n)): rec(rows+[p])
    rec([]); return cnt
for (k, n) in [(2,4),(3,4),(3,5),(4,5),(2,5),(2,6)]:
    b = brute(k, n)
    if k == 2: ex = fact(n)*der(n)
    elif k == 3: ex = fact(n)*k3[n]
    else: ex = fact(n)*(n-1)*(n-2)*(n-3)*r4[n]
    print(f"control brute L({k},{n})={b} formula/OEIS={ex} {'OK' if b==ex else 'MISMATCH'}")
    if k == 3: assert ex == fact(n)*(n-1)*(n-2)*r3[n]
print("\n== squares: L(n,n)/Phi(n-1,n), and negative controls")
for n in range(2, 12):
    L = sq[n]
    r = exp(logL(L) - logPhi(n-1, n)); rn = exp(logL(L) - logPhi(n, n))
    rnc = exp(logL(L) - logPhi(n-1, n, corr=False))
    print(f"n={n:2d}  L/Phi(n-1,n)={float(r):.6f}   L/Phi(n,n)={float(rn):.6f}   L/Phi0(n-1,n)={float(rnc):.4e}")
print("\n== k = n-2 (from exact families)")
for (k, n, L) in [(2,4,fact(4)*der(4)), (3,5,fact(5)*k3[5]), (4,6,fact(6)*5*4*3*r4[6])]:
    print(f"L({k},{n})={L}  L/Phi={float(exp(logL(L)-logPhi(k,n))):.6f}")
print("\n== k=2 (exact n! D_n), k=3 (A000186), k=4 (A000573)")
for n in [5,10,20,50,100,200]:
    out = [f"n={n:3d}"]
    out.append(f"k2 L/Phi={float(exp(logL(fact(n)*der(n))-logPhi(2,n))):.8f} L/GM={float(exp(logL(fact(n)*der(n))-logGM(2,n))):.8f}")
    if n in k3: out.append(f"k3 L/Phi={float(exp(logL(fact(n)*k3[n])-logPhi(3,n))):.8f} L/GM={float(exp(logL(fact(n)*k3[n])-logGM(3,n))):.8f}")
    if n in r4: out.append(f"k4 L/Phi={float(exp(logL(fact(n)*(n-1)*(n-2)*(n-3)*r4[n])-logPhi(4,n))):.8f}")
    print("  ".join(out))
print("max n in A000573:", max(r4), " A000186:", max(k3))
print("\n== Phi vs GM along k = n^a (no exact data; just compares the two formulas)")
for n in [10**3, 10**4, 10**5]:
    for a in [0.3, 0.5, 0.8, 0.95]:
        k = int(n**a)
        print(f"n={n} k={k} log(Phi/GM)={float(logPhi(k,n)-logGM(k,n)):.6f}")
