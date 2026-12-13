# Independent recomputation of the four native_decide facts in Flanagan's #708 Lean
# (written from the Lean DEFINITIONS, not from the repo's verify.py / independent.py).
import sys, numpy as np
from fractions import Fraction as F

def sieve(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return s

# --- 1. the two exact prime sums (L6Tail) ---
P = sieve(10000)
s1 = sum(F(1, p) for p in range(2, 8193) if P[p])
s2 = sum(F(1, p*(p-1)) for p in range(2, 1001) if P[p])
print("recip_sum_8192 =", float(s1), "< 2.461 :", s1 < F(2461, 1000))
print("pp_sum_1000    =", float(s2), "< 0.7731:", s2 < F(7731, 10000))

# --- 2. check_ok (L6Small): recursion step6 over primes, check f-g <= b for primes r <= N <= 2500 ---
def ilog(r, N):  # Nat.log r N : largest j with r^j <= N (0 if N < r)
    j = 0; q = r
    while q <= N: j += 1; q *= r
    return j
L = 2500
b = [F(N) for N in range(L+1)]; u = list(b); f = list(b); g = [F(0)] + [F(1)]*L
half = [F(1, 2**j) for j in range(40)]
viol = 0; checked = 0; minslack = None
for r in range(2, L+1):
    if not P[r]: continue
    for N in range(r, L+1):
        checked += 1
        sl = b[N] - (f[N] - g[N])
        if sl < 0: viol += 1
        if minslack is None or sl < minslack[0]: minslack = (sl, r, N)
    nb, nu, nf, ng = list(b), list(u), list(f), list(g)
    for N in range(L+1):
        k = ilog(r, N)
        if k == 0: 
            nb[N] = max(F(0), b[N] - 1)  # (1/2)^0 term; sum empty
            continue
        sb = sum(half[j]*u[(N + r**j - 1)//r**j] for j in range(1, k+1))
        nb[N] = max(F(0), b[N] - sb - half[k])
        nu[N] = u[N] - sum(half[j]*b[N//r**j] for j in range(1, k+1))
        nf[N] = f[N] - sum(half[j]*f[N//r**j] for j in range(1, k+1))
        ng[N] = g[N] + sum(half[j]*g[N//r**j] for j in range(1, k+1))
    b, u, f, g = nb, nu, nf, ng
print(f"check_ok: {checked} (r,N) pairs, violations {viol}, min slack {float(minslack[0]):.6f} at r={minslack[1]} N={minslack[2]}")

# --- 3. lcheck (L6Large): chord inequality for 2500 < n <= 2e6 ---
M = 2_000_000
PP = sieve(M)
pi = np.cumsum(PP).astype(np.int64)
n = np.arange(M+1, dtype=np.int64)
p1 = pi; p2 = pi[n//2]; p3 = pi[n//3]
# Omega via smallest-prime-factor sieve
Om = np.zeros(M+1, np.int64)
for p in np.nonzero(PP)[0]:
    q = int(p)
    while q <= M:
        Om[q::q] += 1; q *= int(p)
O = np.cumsum(Om)
# spot-check Omega against trial division
import random
def omega_td(x):
    c = 0; d = 2
    while d*d <= x:
        while x % d == 0: x //= d; c += 1
        d += 1
    return c + (1 if x > 1 else 0)
assert all(Om[x] == omega_td(x) for x in random.sample(range(2, M+1), 2000))
ok1 = np.zeros(M+1, bool); ok2 = np.zeros(M+1, bool)
for k in range(7):
    ok1 |= (2**(k+1)) * (2*(p1-p3) + (p2-p3)) <= 2*((k+2)*(n-p2) - (O - (p1-p2)))
    ok2 |= (2**(k+1)) * (2*(p1-p2)) <= 2*((k+2)*(n-p1) - O)
rng = n > 2500
bad = np.nonzero(rng & ~(ok1 & ok2))[0]
print("lcheck: n in (2500, 2e6]:", int(rng.sum()), "values; failures:", len(bad), bad[:10])
# negative control: same check with 7 -> 2 allowed k values must fail somewhere, or with O doubled
okc = np.zeros(M+1, bool)
for k in range(1):
    okc |= (2**(k+1)) * (2*(p1-p2)) <= 2*((k+2)*(n-p1) - O)
print("control (k=0 only, second inequality): failures", int((rng & ~okc).sum()))
# where is it tightest: smallest k needed
