# Independent referee check: compare prime-power exponent profiles (max v_p over a block), via SPF sieve.
import sys
N = 40000
spf = list(range(N+1))
for i in range(2, int(N**0.5)+1):
    if spf[i] == i:
        for j in range(i*i, N+1, i):
            if spf[j] == j: spf[j] = i
def fac(m):
    d = {}
    while m > 1:
        p = spf[m]; e = 0
        while m % p == 0: m //= p; e += 1
        d[p] = e
    return d
FAC = [None, {}] + [fac(m) for m in range(2, N+1)]
def profile(lo, hi):  # max exponent of each prime over lo..hi inclusive (lo>=1)
    pr = {}
    for m in range(lo, hi+1):
        for p, e in FAC[m].items():
            if pr.get(p, 0) < e: pr[p] = e
    return pr
def eq(n, k, m=None):  # does lcm(n+1..n+k) == lcm(m+1..m+k)?
    if m is None: m = n + k
    return profile(n+1, n+k) == profile(m+1, m+k)
# positive controls
print("control lcm(3,4,5)=lcm(4,5,6):", eq(2, 3, 3))
ctrl = [(n, k, j) for k in range(2, 12) for n in range(0, 60) for j in range(1, k) if eq(n, k, n+j)]
print("overlapping-shift equalities found (n,k,shift) first 8:", ctrl[:8], "count", len(ctrl))
# mutation control: a broken profile that ignores exponents (radical only) should find spurious equalities
def rad_eq(n, k):
    a = set(); b = set()
    for m in range(n+1, n+k+1): a |= set(FAC[m])
    for m in range(n+k+1, n+2*k+1): b |= set(FAC[m])
    return a == b
print("mutation (radical-only) spurious adjacent 'equalities' first 5:", [(n,k) for k in range(2,30) for n in range(0,200) if rad_eq(n,k)][:5])
# finite range n+k<=24
print("finite range n+k<=24, adjacent equalities:", [(n, k) for k in range(2, 25) for n in range(0, 25-k) if eq(n, k)])
# wider sweep: k<=150, n<6k (proof only needs n<4k); also k<=12, n<=3000
K = int(sys.argv[1]) if len(sys.argv) > 1 else 150
bad = [(n, k) for k in range(2, K+1) for n in range(0, 6*k) if eq(n, k)]
print(f"sweep k<= {K}, n<6k:", bad)
bad2 = [(n, k) for k in range(2, 13) for n in range(0, 3001) if eq(n, k)]
print("sweep k<=12, n<=3000:", bad2)
