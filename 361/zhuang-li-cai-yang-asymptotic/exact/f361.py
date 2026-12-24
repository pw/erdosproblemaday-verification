# Independent check for Erdos #361: exact F_c(n) by branch-and-bound, and Gamma_n(c) from the paper's formula.
import sys, math
from fractions import Fraction as Fr
sys.setrecursionlimit(10000)

def F(N, n):
    """max |A|, A subset {1..N}, no subset sum equal to n. DFS from large to small, bitset of subset sums <= n."""
    mask = (1 << (n + 1)) - 1
    best = [0]
    # greedy lower bound: all elements > n (none, since N may be < n) ... start with 0
    def dfs(x, sums, size):
        if size + x <= best[0]:
            return
        if x == 0:
            best[0] = size
            return
        new = (sums | (sums << x)) & mask
        if not (new >> n) & 1:
            dfs(x - 1, new, size + 1)
        dfs(x - 1, sums, size)
    dfs(N, 1, 0)
    return best[0]

def qn(n):
    q = 1
    while n % q == 0: q += 1
    return q

def primes(m):
    s = [True]*(m+1); s[0]=s[1]=False
    for i in range(2,int(m**.5)+1):
        if s[i]:
            for j in range(i*i,m+1,i): s[j]=False
    return [i for i in range(m+1) if s[i]]
PR = primes(3000)

def P(p, d):
    return sum(max(Fr(0), d - Fr(j, p-1)) for j in range(p-1)) / p

def S(d, K=600):
    best = Fr(0)
    for k in range(1, K):
        tot = Fr(0)
        j = 1
        while Fr(j, k+1) < d and j < k:
            tot += min(d, Fr(j, k)) - Fr(j, k+1)
            j += 1
        best = max(best, tot)
    return max(best, d*d/2)  # d^2/2 is the k->infinity limit

def M(n, d):
    vals = [d / qn(n), S(d)]
    for p in PR[:120]:
        if n % p: vals.append(P(p, d))
    vals.append(d*d/2)  # limit of P_p as p->infinity along primes not dividing n
    return max(vals)

def Gamma(n, c):
    if c <= Fr(1,2): return M(n, c)
    if c < 1: return c - Fr(1,2) + M(n, 1 - c)
    return c - Fr(1,2)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "ex":   # the c=3/4 example
        c = Fr(3,4)
        for n in [int(a) for a in sys.argv[2:]]:
            N = (3*n)//4
            f = F(N, n); g = Gamma(n, c)
            print(f"n={n} n%12={n%12} N={N} F={f} F/n={f/n:.4f} Gamma={g} nGamma={float(n*g):.3f} F>=nGamma-2:{f >= n*g-2}", flush=True)
    elif mode == "sharp":  # check F >= n Gamma - 2 on a grid of c, small n
        nmax = int(sys.argv[2]); bad = 0; cnt = 0
        cs = [Fr(a, b) for b in (2,3,4,5,6,7,8,10,12) for a in range(1, 2*b) ]
        cs = sorted(set(cs))
        for n in range(1, nmax+1):
            for c in cs:
                N = math.floor(c*n)
                f = F(N, n); g = Gamma(n, c); cnt += 1
                if f < n*g - 2:
                    bad += 1; print("VIOLATION", n, c, f, float(n*g))
        print(f"sharp check: n<= {nmax}, {len(cs)} values of c, {cnt} pairs, violations {bad}")
