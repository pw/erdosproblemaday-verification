"""HY 23 Dec 2026: (1) Section 4 pair-collision probability <= 1/q, Monte Carlo, with negative control;
(2) Section 5 periodic count per residue pair, exact; (3) parameter orders vs L."""
import random, math
from collections import Counter
rng = random.Random(1186)
# (1) two points a,b in R^D differing by >= sep in coordinate 0; Z uniform [0,q]^D; event |  |a-Z|^2-|b-Z|^2 | < 1
def coll(q, D, sep, trials):
    hits = 0
    for _ in range(trials):
        a = [rng.uniform(0, q) for _ in range(D)]
        b = a[:]; b[0] = a[0] + sep * rng.choice([-1, 1]); b[1] = a[1] + rng.uniform(-3, 3)
        Z = [rng.uniform(0, q) for _ in range(D)]
        if abs(sum((x - z)**2 for x, z in zip(a, Z)) - sum((x - z)**2 for x, z in zip(b, Z))) < 1: hits += 1
    return hits / trials
for q, sep in [(10, 1.0), (10, 3.0), (25, 1.0), (10, 0.2)]:
    pr = coll(q, 3, sep, 400000)
    print(f"collision q={q} sep={sep}: {pr:.5f} vs 1/q={1/q:.5f}  {'OK' if pr <= 1/q*1.02 else 'EXCEEDS (expected only for sep<1)'}")
# (2) periodic count: for k, N, n count (a,d) a>=1,d>=1,a+(k-1)d<=n by residues; compare with n^2/(2(k-1)N^2)
for k, N, n in [(3, 5, 3000), (4, 7, 4000), (5, 6, 5000)]:
    cnt = Counter()
    for d in range(1, (n - 1) // (k - 1) + 1):
        top = n - (k - 1) * d
        for r in range(N):           # a in [1, top] with a % N == r
            c = (top - r) // N + (1 if r == 0 else 0) if r else top // N
            if r: c = (top - r) // N + 1 if top >= r else 0
            cnt[(r, d % N)] += c
    pred = n * n / (2 * (k - 1) * N * N)
    dev = max(abs(v - pred) for v in cnt.values())
    tot = sum(cnt.values()); exact = sum(n - (k - 1) * d for d in range(1, (n - 1)//(k - 1) + 1))
    print(f"periodic k={k} N={N} n={n}: pairs={len(cnt)} pred={pred:.1f} maxdev={dev:.1f} (O(n): dev/n={dev/n:.3f}) total {tot}=={exact}")
# (3) orders with L = log k (natural), D = sqrt(k)/L^3, H = D L^2, eps = L^-1/4, p = L^6/sqrt k
print("L, eps, (1/2-2eps), D*L/(eps^2 H)=L^-1/2, D^2 L^3/(eps^2 k)=L^-5/2, (DL+logq)/(pk)~L^-2, exponent (1/2-2eps)(1/2-6lnL/L)")
for L in [50, 256, 1000, 4096, 10**5]:
    eps = L**-0.25
    e = (0.5 - 2*eps) * (0.5 - 6*math.log(L)/L)
    print(L, round(eps,3), round(0.5-2*eps,3), round(L**-0.5,4), f"{L**-2.5:.2e}", f"{L**-2.0:.2e}", round(e,4))
