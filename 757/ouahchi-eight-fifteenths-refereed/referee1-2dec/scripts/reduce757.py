#!/usr/bin/env python3
"""757 reduction check by a different route: for random integer (4,5)-sets A,
compute the largest Sidon subset DIRECTLY (sums a+b, a<=b, pairwise distinct) and
compare with |A| - tau(H(A)) (3-AP hypergraph); check linear, m <= n - 2c, and h >= 8N/15.
Negative control: on non-(4,5) sets (with additive quadruples) the identity h = N - tau can fail.
Also checks Remark 1 arithmetic: floor((7N-6)/15) <= floor(4N/9) for 3<=N<=28, fails at 29."""
import itertools, random, sys
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)

def is45(A):
    for Q in itertools.combinations(A, 4):
        if len({abs(a - b) for a, b in itertools.combinations(Q, 2)}) < 5: return False
    return True

def sidon(S):
    sums = set()
    for i, a in enumerate(S):
        for b in S[i:]:
            if a + b in sums: return False
            sums.add(a + b)
    return True

def hmax(A):
    for k in range(len(A), 0, -1):
        for S in itertools.combinations(A, k):
            if sidon(S): return k
    return 0

def aps(A):
    s = set(A)
    return [(a, (a + c) // 2, c) for a, c in itertools.combinations(sorted(A), 2) if (a + c) % 2 == 0 and (a + c) // 2 in s]

def tau(E, V):
    for k in range(len(V) + 1):
        for T in itertools.combinations(V, k):
            S = set(T)
            if all(S & set(e) for e in E): return k

def comps(E):
    p = {}
    def f(x):
        p.setdefault(x, x)
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b, c in E: p[f(a)] = f(b); p[f(b)] = f(c)
    return len({f(v) for e in E for v in e})

def rand45(N, span):
    A = []
    tries = 0
    while len(A) < N and tries < 3000:
        tries += 1
        x = rng.randrange(span)
        if x in A: continue
        if all(len({abs(a - b) for a, b in itertools.combinations(Q + (x,), 2)}) >= 5 for Q in itertools.combinations(A, 3)): A.append(x)
    return sorted(A) if len(A) == N else None

ok = bad = 0; minratio = 9; lin_fail = sp_fail = 0; tested = 0; with_edges = 0
for trial in range(250):
    N = rng.randint(7, 13)
    A = rand45(N, rng.choice((40, 60, 100, 200)))
    if A is None: continue
    tested += 1
    E = aps(A)
    if E: with_edges += 1
    pairs = [p for e in E for p in itertools.combinations(e, 2)]
    if len(pairs) != len(set(pairs)): lin_fail += 1
    n = len({v for e in E for v in e}); c = comps(E) if E else 0
    if len(E) > n - 2 * c: sp_fail += 1
    h = hmax(A); t = tau(E, A)
    if h == N - t: ok += 1
    else: bad += 1
    minratio = min(minratio, h / N)
    if 15 * h < 8 * N: print("THEOREM A FAILS", A)
print(f"(4,5)-sets tested {tested} (with >=1 3-AP: {with_edges}); h == N - tau: {ok}, mismatches {bad}; linear failures {lin_fail}; m<=n-2c failures {sp_fail}; min h/N {minratio:.4f} (8/15={8/15:.4f})")
# negative control: sets that are NOT (4,5): identity should fail somewhere
nb = 0; nt = 0
for trial in range(300):
    N = rng.randint(6, 10); A = sorted(rng.sample(range(25), N))
    if is45(A): continue
    nt += 1
    if hmax(A) != N - tau(aps(A), A): nb += 1
print(f"negative control: non-(4,5) random sets {nt}, identity h == N - tau FAILS on {nb}")
print("Remark 1:", all((7*N - 6)//15 <= (4*N)//9 for N in range(3, 29)), "at N=29:", (7*29-6)//15, "vs", (4*29)//9)
