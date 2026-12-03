#!/usr/bin/env python3
"""Seat D: structured (4,5)-sets of size 20-60 and their 3-AP hypergraphs.
 * fast (4,5) test = weak Sidon + linear 3-AP hypergraph; first VERIFIED against the literal
   definition (>= 5 distinct distances in every 4-subset) on random sets, both directions.
 * sets: greedy AP-maximising (4,5)-sets (exact rationals), the self-similar S_K (5/9 construction),
   and random subsets of S_K.
 * tau(H(A)) exactly by RC2 MaxSAT; the largest Sidon subset h(A) SEPARATELY and directly
   (all solutions of a+b=c+d, a<=b, c<=d, read off the sum table, each forbidden by a clause; RC2).
 Reports h vs N - tau, h vs (8N+6c)/15, phi(H(A)) = 3n+4m+2c-15tau, m <= n-2c, F7-freeness."""
import itertools, random, sys, collections
from fractions import Fraction as Fr
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def is45_literal(A):
    for Q in itertools.combinations(A, 4):
        if len({abs(a - b) for a, b in itertools.combinations(Q, 2)}) < 5:
            return False
    return True

def aps(A):
    S = set(A); out = []
    for a, c in itertools.combinations(sorted(A), 2):
        b = (a + c) / 2 if isinstance(a, Fr) else Fr(a + c, 2)
        if b in S:
            out.append((a, b, c))
    return out

def is45_fast(A):
    sums = set()
    for a, b in itertools.combinations(A, 2):
        if a + b in sums:
            return False
        sums.add(a + b)
    pairs = set()
    for t in aps(A):
        for p in itertools.combinations(t, 2):
            if p in pairs:
                return False
            pairs.add(p)
    return True

# --- control: literal vs fast on random small integer sets (many fail, many pass)
agree = {True: 0, False: 0}
for _ in range(4000):
    k = rng.randint(4, 9)
    A = [Fr(x) for x in rng.sample(range(0, rng.choice([20, 40, 80])), k)]
    l, f = is45_literal(A), is45_fast(A)
    assert l == f, ("MISMATCH", A, l, f)
    agree[l] += 1
print("control literal==fast on 4000 random sets: (4,5) %d, not %d" % (agree[True], agree[False]), flush=True)

def has_f7(E):
    edges = set(frozenset(e) for e in E)
    inc = collections.defaultdict(list)
    for e in edges:
        for v in e:
            inc[v].append(e)
    for x, L in inc.items():
        for three in itertools.combinations(L, 3):
            arms = [tuple(e - {x}) for e in three]
            for bits in range(4):
                s = frozenset(arms[k][(bits >> k) & 1] for k in range(3))
                sc = frozenset(arms[k][1 - ((bits >> k) & 1)] for k in range(3))
                if s in edges and sc in edges:
                    return True
    return False

def comps(E):
    par = {}
    def f(a):
        par.setdefault(a, a)
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for a, b, c in E:
        par[f(a)] = f(b); par[f(a)] = f(c)
    vs = {v for e in E for v in e}
    return len({f(v) for v in vs}), len(vs)

def maxsat_min_hit(sets, universe):
    idx = {v: i + 1 for i, v in enumerate(universe)}
    w = WCNF()
    for s in sets:
        w.append([idx[v] for v in s])
    for v in universe:
        w.append([-idx[v]], weight=1)
    with RC2(w) as r:
        r.compute(); return r.cost

def tau(E, A):
    return maxsat_min_hit(E, A) if E else 0

def sidon_direct(A):
    """largest S subset of A with all sums a+b (a<=b) distinct; constraints from the sum table"""
    reps = collections.defaultdict(list)
    for i, a in enumerate(A):
        for b in A[i:]:
            reps[a + b].append((a, b))
    bad = []
    for s, L in reps.items():
        for (a, b), (c, d) in itertools.combinations(L, 2):
            bad.append(set((a, b, c, d)))
    # max |S| with no bad set fully inside S  ==  N - min hitting set of the bad sets
    return len(A) - (maxsat_min_hit(bad, A) if bad else 0), len(bad)

def greedy45(N, seed):
    r = random.Random(seed)
    A = [Fr(0), Fr(1)]
    while len(A) < N:
        S = set(A); cands = set()
        for a in A:
            for b in A:
                if a != b:
                    cands.add(2 * a - b); cands.add((a + b) / 2)
        cands -= S
        cands = list(cands); r.shuffle(cands)
        best = None; bestk = -1
        base = len(aps(A))
        for x in cands[:400]:
            B = A + [x]
            if not is45_fast(B):
                continue
            k = len(aps(B)) - base
            if k > bestk:
                best, bestk = x, k
        if best is None:
            A.append(Fr(r.randint(10**6, 10**7)))
        else:
            A.append(best)
    return sorted(A)

def SK(K):
    O = [Fr(v) for v in (0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269)]
    phi = lambda x: Fr(101) + Fr(18, 269) * x
    cur = list(O); S = set(O)
    for _ in range(K):
        cur = [phi(x) for x in cur]; S |= set(cur)
    return sorted(S)

def report(name, A):
    E = aps(A)
    ok45 = is45_fast(A)
    c, n = comps(E); m = len(E)
    t = tau(E, A)
    h, nbad = sidon_direct(A)
    N = len(A)
    phi = 3 * n + 4 * m + 2 * c - 15 * t
    slack = 15 * h - (8 * N + 6 * c)
    f7 = has_f7(E)
    line = ("%-14s N=%2d n=%2d m=%2d c=%d tau=%2d h=%2d  h==N-tau:%s  m<=n-2c:%s F7:%s (4,5):%s  "
            "phi(H)=%3d  15h-(8N+6c)=%3d  15h-8N=%3d" % (name, N, n, m, c, t, h, h == N - t, m <= n - 2 * c,
                                                        f7, ok45, phi, slack, 15 * h - 8 * N))
    print(line, flush=True)
    return dict(name=name, N=N, phi=phi, slack=slack, ok=(h == N - t and m <= n - 2 * c and not f7 and ok45 and phi >= 0 and slack >= 0))

res = []
# control: a non-(4,5) set where h != N - tau is possible (additive quadruple not a 3-AP)
A = [Fr(v) for v in (0, 1, 3, 4, 7, 9)]
E = aps(A); h, _ = sidon_direct(A)
print("control non-(4,5) set %s: (4,5)=%s h_direct=%d N-tau=%d" % ([int(v) for v in A], is45_fast(A), h, len(A) - tau(E, A)))
for K in range(1, 6):
    res.append(report("S_%d" % K, SK(K)))
for N in (20, 30, 40, 50, 60):
    for s in range(3):
        res.append(report("greedy%d.%d" % (N, s), greedy45(N, 1000 * N + s)))
S5 = SK(5)
for s in range(10):
    k = rng.randint(20, len(S5) - 1)
    res.append(report("subS5.%d" % s, sorted(rng.sample(S5, k))))
print("all ok:", all(r["ok"] for r in res), " min phi(H(A)):", min(r["phi"] for r in res),
      " min 15h-(8N+6c):", min(r["slack"] for r in res))
