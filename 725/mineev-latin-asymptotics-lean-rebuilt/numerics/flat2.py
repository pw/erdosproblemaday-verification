# Flatness test at d=2: number of completions f(B^c) of a 2xn Latin rectangle, by cycle type of
# sigma = r2 r1^{-1} (B = support of the two rows, a union of even cycles). Independent of the
# submitter's code. f(G) = # ordered decompositions of G into perfect matchings, memoised with
# states canonicalised by sorting the column masks (f is invariant under column permutation).
import sys, math
from functools import lru_cache
sys.setrecursionlimit(10000)
def pms(masks):
    n = len(masks); out = []
    def rec(c, used, chosen):
        if c == n: out.append(tuple(chosen)); return
        m = masks[c] & ~used
        while m:
            b = m & -m; m ^= b
            chosen.append(b); rec(c+1, used | b, chosen); chosen.pop()
    rec(0, 0, []); return out
@lru_cache(maxsize=None)
def f(state):
    if all(m == 0 for m in state): return 1
    tot = 0
    for M in pms(state):
        tot += f(tuple(sorted(a & ~b for a, b in zip(state, M))))
    return tot
def partitions(n, mn=2):
    if n == 0: yield []; return
    for p in range(mn, n+1):
        for rest in partitions(n-p, p): yield [p] + rest
def zl(lam):
    z = 1
    for p in set(lam): c = lam.count(p); z *= p**c * math.factorial(c)
    return z
n = int(sys.argv[1]); full = (1 << n) - 1
LS = {2:2,3:12,4:576,5:161280,6:812851200,7:61479419904000,8:108776032459082956800,9:5524751496156892842531225600}
if n <= 6:  # positive control: f(K_{n,n}) = L(n,n)
    v = f(tuple([full]*n)); print("control f(K_nn) =", v, "L(n,n) =", LS[n], "OK" if v == LS[n] else "MISMATCH")
tot = 0; res = []
for lam in partitions(n):
    sigma = []; s = 0
    for p in lam: sigma += [s + (i+1) % p for i in range(p)]; s += p
    state = tuple(sorted(full & ~(1 << c) & ~(1 << sigma[c]) for c in range(n)))
    fc = f(state); c = len(lam)
    NB = math.factorial(n) * (math.factorial(n) // zl(lam)) // 2**c
    tot += NB * 2**c * fc; res.append((lam, fc))
print("control sum_B f(B) f(B^c) =", tot, "L(n,n) =", LS[n], "OK" if tot == LS[n] else "MISMATCH")
mx = max(r[1] for r in res); mn = min(r[1] for r in res)
avg = LS[n] / (math.factorial(n) * sum(math.factorial(n)//zl(l) for l,_ in res))
for lam, fc in res: print(f"  type {lam}: completions {fc}  /avg = {fc/avg:.5f}")
print(f"n={n} max/min = {mx/mn:.6f}  (max/min - 1)*n^2 = {(mx/mn-1)*n*n:.3f}  states={f.cache_info().currsize}")
