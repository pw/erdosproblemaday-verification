#!/usr/bin/env python3
"""Seat D: enumerate ALL linear F7-free 3-graphs on a fixed V-point set (isolated points allowed)
up to isomorphism, edge by edge, with nauty canonical certificates (pynauty) on the coloured
point/edge incidence graph.  No fresh-label trick, no WL hash, no VF2: a different route from both
the author's gen_classes.py and seat C's my757.py.
For every class: n = non-isolated points, m, c, exact tau (bitmask search), phi = 3n+4m+2c-15tau.
Usage: gen11.py V MMAX [--nof7]
"""
import sys, itertools, time, collections
from pynauty import Graph, certificate

V = int(sys.argv[1]); MMAX = int(sys.argv[2]); NOF7 = "--nof7" in sys.argv
TRI = list(itertools.combinations(range(V), 3))
PIDX = {p: i for i, p in enumerate(itertools.combinations(range(V), 2))}
TPAIRS = [(1 << PIDX[(a, b)]) | (1 << PIDX[(a, c)]) | (1 << PIDX[(b, c)]) for a, b, c in TRI]
TMASK = [(1 << a) | (1 << b) | (1 << c) for a, b, c in TRI]
SUBS = [[] for _ in range(V + 1)]
for s in range(1 << V):
    SUBS[bin(s).count("1")].append(s)

def has_f7_with(E, t):
    """E: list of triples (tuples) WITHOUT t; is there an F7 copy in E+[t] using t?"""
    edges = set(frozenset(e) for e in E); T = frozenset(t); edges.add(T)
    pe = {}
    inc = collections.defaultdict(list)
    for e in edges:
        for p in itertools.combinations(sorted(e), 2):
            pe[p] = e
        for v in e:
            inc[v].append(e)
    def edge_of(a, b):
        return pe.get((a, b) if a < b else (b, a))
    def check_centre(x, three):
        arms = [tuple(sorted(e - {x})) for e in three]
        for bits in range(4):  # pick s; complement s'; 8 picks = 4 complementary pairs
            s = frozenset(arms[k][(bits >> k) & 1] for k in range(3))
            sc = frozenset(arms[k][1 - ((bits >> k) & 1)] for k in range(3))
            if s in edges and sc in edges:
                return True
        return False
    # case A: t is an edge through the centre x
    for x in t:
        others = [e for e in inc[x] if e != T]
        for f, g in itertools.combinations(others, 2):
            if check_centre(x, (T, f, g)):
                return True
    # case B: t is one of the two edges avoiding the centre
    s1, s2, s3 = t
    for f in inc[s1]:
        if f == T:
            continue
        for x in f - {s1}:
            if x in T:
                continue
            g = edge_of(x, s2); h = edge_of(x, s3)
            if g is None or h is None or g == T or h == T or len({f, g, h}) < 3:
                continue
            if check_centre(x, (f, g, h)):
                return True
    return False

def tau_of(E):
    ms = [TMASK[TRI.index(e)] if False else ((1 << e[0]) | (1 << e[1]) | (1 << e[2])) for e in E]
    if not ms:
        return 0
    for t in range(1, V + 1):
        for s in SUBS[t]:
            if all(s & e for e in ms):
                return t
    raise RuntimeError

def comps(E):
    par = list(range(V))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for a, b, c in E:
        par[f(a)] = f(b); par[f(a)] = f(c)
    vs = {v for e in E for v in e}
    return len({f(v) for v in vs}), len(vs)

def cert(E):
    m = len(E)
    adj = {V + i: list(e) for i, e in enumerate(E)}
    g = Graph(V + m, directed=False, adjacency_dict=adj,
              vertex_coloring=[set(range(V)), set(range(V, V + m))] if m else [set(range(V))])
    return certificate(g)

DUMP = sys.argv[sys.argv.index("--dump") + 1] if "--dump" in sys.argv else None
dump = []
t0 = time.time()
level = [((), 0)]   # (tuple of triple indices, used-pair mask)
stats = collections.Counter()      # (n, m, connected) -> classes
minphi = {}                        # (n, connected) -> min phi
eq_conn = []                       # connected equality cases
viol = []
total_classes = 0
for m in range(0, MMAX + 1):
    # evaluate this level
    for idxs, _ in level:
        E = [TRI[i] for i in idxs]
        c, n = comps(E)
        tau = tau_of(E)
        phi = 3 * n + 4 * m + 2 * c - 15 * tau
        stats[(n, m, c == 1)] += 1
        key = (n, c == 1)
        if key not in minphi or phi < minphi[key][0]:
            minphi[key] = (phi, E)
        if phi < 0:
            viol.append((phi, E))
        if c == 1 and phi == 0:
            eq_conn.append(E)
        if c == 1 and phi <= 7 and DUMP:
            dump.append((phi, E))
    total_classes += len(level)
    print("m=%d classes(on %d points)=%d  cumulative=%d  t=%.1fs" % (m, V, len(level), total_classes, time.time() - t0), flush=True)
    if m == MMAX:
        break
    seen = {}
    for idxs, used in level:
        E = [TRI[i] for i in idxs]
        for j in range(len(TRI)):
            if TPAIRS[j] & used or j in idxs:
                continue
            if not NOF7 and has_f7_with(E, TRI[j]):
                continue
            ni = tuple(sorted(idxs + (j,)))
            F = [TRI[i] for i in ni]
            k = cert(F)
            if k not in seen:
                seen[k] = (ni, used | TPAIRS[j])
    level = list(seen.values())
    if not level:
        print("no classes with %d edges" % (m + 1)); break

print("\n(n, m, connected) -> number of classes")
for k in sorted(stats):
    print(k, stats[k])
byn = collections.Counter(); byn_m = collections.Counter()
for (n, m, conn), v in stats.items():
    byn[n] += v
    if m <= 10:
        byn_m[n] += v
print("classes by n (all m reached):", dict(sorted(byn.items())))
print("cumulative classes with n<=10:", sum(v for n, v in byn.items() if 1 <= n <= 10))
print("classes with n=%d and m<=10: %d" % (V, byn_m[V]))
print("connected classes with n=%d by m:" % V, {m: stats[(V, m, True)] for m in range(MMAX + 1) if stats[(V, m, True)]})
print("min phi by (n, connected):")
for k in sorted(minphi):
    print("  ", k, minphi[k][0], minphi[k][1] if minphi[k][0] <= 1 else "")
print("connected equality cases (phi=0):", len(eq_conn))
for E in eq_conn:
    print("   ", E)
print("VIOLATIONS:", len(viol))
for v in viol[:20]:
    print("   ", v)
print("done t=%.1fs" % (time.time() - t0))
if DUMP:
    import json; json.dump(dump, open(DUMP, "w")); print("dumped", len(dump))
