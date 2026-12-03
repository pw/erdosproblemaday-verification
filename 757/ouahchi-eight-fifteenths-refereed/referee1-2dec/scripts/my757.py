#!/usr/bin/env python3
"""Seat C independent checker for the 757 transversal inequality
   phi(H) = 3n + 4m + 2c - 15 tau >= 0   for linear F7-free 3-graphs.
Own generator (connected linear 3-graphs grown edge by edge, iso-dedup via
networkx on the incidence graph), own F7 test (5 edges / 7 vertices / degree
multiset 3,2,2,2,2,2,2 / linear), own exact tau (subset search).
Usage: my757.py NMAX [--nof7filter]
"""
import sys, itertools, collections, time
import networkx as nx
from networkx.algorithms.isomorphism import categorical_node_match

NMAX = int(sys.argv[1])
NOF7 = "--nof7filter" in sys.argv
MMAX = int(sys.argv[sys.argv.index("--mmax")+1]) if "--mmax" in sys.argv else 99

def verts(E):
    return sorted({v for e in E for v in e})

def linear(E):
    seen = set()
    for e in E:
        for p in itertools.combinations(sorted(e), 2):
            if p in seen: return False
            seen.add(p)
    return True

def is_F7(five):
    vs = collections.Counter(v for e in five for v in e)
    return len(vs) == 7 and sorted(vs.values()) == [2,2,2,2,2,2,3] and linear(five)

def has_F7_incremental(E, new):
    # any F7 copy in E+new must use new (E is already F7-free)
    for four in itertools.combinations(E, 4):
        if is_F7(list(four) + [new]): return True
    return False

def has_F7_full(E):
    return any(is_F7(list(f)) for f in itertools.combinations(E, 5))

def tau(E):
    V = verts(E)
    Es = [frozenset(e) for e in E]
    for k in range(0, len(V) + 1):
        for T in itertools.combinations(V, k):
            S = set(T)
            if all(e & S for e in Es): return k
    raise RuntimeError

def ncomp(E):
    G = nx.Graph()
    for e in E:
        a, b, c = e; G.add_edge(a, b); G.add_edge(b, c)
    return nx.number_connected_components(G)

def incidence(E):
    G = nx.Graph()
    for i, e in enumerate(E):
        G.add_node(('e', i), t='e')
        for v in e:
            G.add_node(('v', v), t='v'); G.add_edge(('e', i), ('v', v))
    return G

NM = categorical_node_match('t', None)

class Store:
    def __init__(self): self.b = collections.defaultdict(list)
    def add(self, E):
        G = incidence(E)
        h = (len(verts(E)), nx.weisfeiler_lehman_graph_hash(G, node_attr='t', iterations=4))
        for E2, G2 in self.b[h]:
            if nx.is_isomorphic(G, G2, node_match=NM): return False
        self.b[h].append((E, G)); return True
    def items(self): return [E for L in self.b.values() for E, _ in L]

t0 = time.time()
level = [[(0, 1, 2)]]
allc = [[(0, 1, 2)]]
m = 1
while level and m < MMAX:
    st = Store()
    for E in level:
        V = verts(E); n = len(V)
        used = {p for e in E for p in itertools.combinations(sorted(e), 2)}
        cands = set()
        # new edge: 3 old vertices, 2 old + 1 new, 1 old + 2 new
        for k_new in (0, 1, 2):
            if n + k_new > NMAX: continue
            newv = list(range(n, n + k_new))
            for olds in itertools.combinations(V, 3 - k_new):
                e = tuple(sorted(list(olds) + newv))
                if any(p in used for p in itertools.combinations(e, 2)): continue
                cands.add(e)
        for e in cands:
            if not NOF7 and has_F7_incremental(E, e): continue
            st.add(E + [e])
    level = st.items()
    allc += level
    m += 1
    print(f"m={m}: {len(level)} connected classes  t={time.time()-t0:.1f}s", flush=True)

stats = collections.Counter(); eq = []; viol = []; mut9 = []; mut11eq = []; mut11v = []; bynm = collections.Counter()
for E in allc:
    n, mm, c = len(verts(E)), len(E), 1
    assert linear(E) and ncomp(E) == 1
    f7 = has_F7_full(E)
    if not NOF7: assert not f7
    t = tau(E)
    phi = 3*n + 4*mm + 2*c - 15*t
    bynm[n] += 1
    if phi < 0: viol.append((n, mm, t, phi, E, f7))
    if phi == 0: eq.append((n, mm, t, E))
    if 9*t > 3*n + mm: mut9.append((n, mm, t, E))
    if 11*t > 3*n + 2*mm + c: mut11v.append((n, mm, t, E))
    if 11*t == 3*n + 2*mm + c: mut11eq.append((n, mm, t, E))
print("connected classes by n:", dict(sorted(bynm.items())), "total", len(allc))
print("VIOLATIONS of 15tau<=3n+4m+2c:", len(viol))
for v in viol[:10]: print("   ", v)
print("equality cases (connected):", len(eq))
for v in eq: print("   ", v)
print("mutation 9tau<=3n+m violated by:", len(mut9))
for v in mut9[:6]: print("   ", v)
print("candidate 11tau<=3n+2m+c violated by:", len(mut11v), " equality:", len(mut11eq))
for v in mut11eq[:6]: print("   ", v)
# count all (possibly disconnected) classes with <= NMAX non-isolated vertices, incl. empty
cnt = [0]*(NMAX+1)
for E in allc: cnt[len(verts(E))] += 1
# multiset partitions: number of multisets of connected classes with total vertices <= NMAX
ways = [1] + [0]*NMAX
for size in range(3, NMAX+1):
    for _ in range(cnt[size]):
        for tot in range(NMAX, size - 1, -1):
            # unbounded multiplicity: iterate
            pass
# proper unbounded knapsack over item types
ways = [1] + [0]*NMAX
for size in range(3, NMAX+1):
    for _ in range(cnt[size]):
        for tot in range(size, NMAX+1):
            ways[tot] += ways[tot-size]
print("all classes (multisets of connected) by exact n:", ways, " sum incl empty:", sum(ways), " excl empty:", sum(ways)-1)
print(f"done t={time.time()-t0:.1f}s")
