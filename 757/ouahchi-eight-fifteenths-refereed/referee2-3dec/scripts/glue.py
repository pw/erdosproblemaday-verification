#!/usr/bin/env python3
"""Seat D: glue the paper's own gadgets onto light blocks, exhaustively over placements.
Blocks: every connected linear F7-free class on <= 11 points with phi <= 7 (logs/light11.json, from gen11.py).
Gadgets (new vertices are fresh labels):
  I   : u; e_k={u,a_k,b_k}; cap {a1,a2,z};  b1,b2,a3,b3 in K   (Lemma 6 type I shape)
  II  : u; e_k={u,a_k,b_k}; cap {a1,a2,a3}; b1,b2,b3 in K      (Lemma 6 type II shape)
  1b  : {p,q,w}                                                  (Lemma 1(b))
  1c  : {p,q,w},{w,v,w'}                                         (Lemma 1(c))
  71  : {a3,b3,w},{w,b1,b2}                                      (case 7.1)
  id  : identify two vertices p,q of K                           (case 8.B)
  X3/X2/XI : equality cases joined by an edge through 3 / 2(+new vertex) blocks, or identified at a vertex.
Every result is checked linear and F7-free (else discarded and counted) and phi computed with exact tau (RC2)."""
import itertools, json, sys, collections, time
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF

T0 = time.time()
blocks = [(p, [tuple(e) for e in E]) for p, E in json.load(open(sys.argv[1]))]

def linear(E):
    seen = set()
    for e in E:
        if len(set(e)) < 3:
            return False
        for p in itertools.combinations(sorted(e), 2):
            if p in seen:
                return False
            seen.add(p)
    return True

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

def tau(E):
    X = sorted({v for e in E for v in e}); ix = {v: i + 1 for i, v in enumerate(X)}
    w = WCNF()
    for e in E:
        w.append([ix[v] for v in e])
    for v in X:
        w.append([-ix[v]], weight=1)
    with RC2(w) as r:
        r.compute(); return r.cost

def comps(E):
    par = {}
    def f(a):
        par.setdefault(a, a)
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for a, b, c in E:
        par[f(a)] = f(b); par[f(a)] = f(c)
    return len({f(v) for e in E for v in e})

def phi(E):
    n = len({v for e in E for v in e})
    return 3 * n + 4 * len(E) + 2 * comps(E) - 15 * tau(E)

F7 = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6)]
print('control: phi(F7)=%d has_f7=%s; phi(edge)=%d; has_f7(F7 minus edge)=%s' % (phi(F7), has_f7(F7), phi([(0,1,2)]), has_f7(F7[:4])))
stats = {}
def rec(g, E, info):
    st = stats.setdefault(g, {"tested": 0, "nonlinear": 0, "F7": 0, "min": None, "zeros": 0, "neg": []})
    if not linear(E):
        st["nonlinear"] += 1; return
    if has_f7(E):
        st["F7"] += 1; return
    st["tested"] += 1
    p = phi(E)
    if st["min"] is None or p < st["min"][0]:
        st["min"] = (p, info, E)
    if p == 0:
        st["zeros"] += 1
    if p < 0:
        st["neg"].append((p, info, E))

def adjacent(E, a, b):
    return any(a in e and b in e for e in E)

U, A1, A2, A3, Z, W, W2 = 101, 102, 103, 104, 105, 106, 107
for bi, (pk, K) in enumerate(blocks):
    X = sorted({v for e in K for v in e})
    if pk <= 3:
        for b in itertools.combinations(X, 3):           # type II gadget
            rec("II", K + [(U, A1, b[0]), (U, A2, b[1]), (U, A3, b[2]), (A1, A2, A3)], (bi, pk, b))
        for b1, b2 in itertools.combinations(X, 2):      # type I gadget
            for a3, b3 in itertools.combinations([x for x in X if x not in (b1, b2)], 2):
                if adjacent(K, a3, b3):
                    continue
                rec("I", K + [(U, A1, b1), (U, A2, b2), (U, a3, b3), (A1, A2, Z)], (bi, pk, b1, b2, a3, b3))
        for p, q in itertools.combinations(X, 2):        # lemma 1(c) gadget
            if adjacent(K, p, q):
                continue
            for v in X:
                if v not in (p, q):
                    rec("1c", K + [(p, q, W), (W, v, W2)], (bi, pk, p, q, v))
        for (p, q), (r, s) in itertools.combinations(itertools.combinations(X, 2), 2):   # case 7.1 gadget
            if len({p, q, r, s}) == 4 and not adjacent(K, p, q) and not adjacent(K, r, s):
                rec("71", K + [(p, q, W), (W, r, s)], (bi, pk, p, q, r, s))
    for p, q in itertools.combinations(X, 2):            # lemma 1(b) gadget
        if not adjacent(K, p, q):
            rec("1b", K + [(p, q, W)], (bi, pk, p, q))
    if pk <= 4:
        for p, q in itertools.combinations(X, 2):        # identify p,q (case 8.B)
            KE = [tuple(p if x == q else x for x in e) for e in K]
            rec("id", KE, (bi, pk, p, q))
    if bi % 100 == 0:
        print("block %d/%d t=%.0fs" % (bi, len(blocks), time.time() - T0), flush=True)

# cross-block gluings of the equality cases
eq = [E for p, E in blocks if p == 0]
lib = [(gi, v) for gi, E in enumerate(eq) for v in sorted({x for e in E for x in e})]
def shift(E, off):
    return [tuple(x + off for x in e) for e in E]
for (g1, v1), (g2, v2), (g3, v3) in itertools.combinations_with_replacement(lib, 3):
    E = shift(eq[g1], 0) + shift(eq[g2], 1000) + shift(eq[g3], 2000) + [(v1, v2 + 1000, v3 + 2000)]
    rec("X3", E, (g1, v1, g2, v2, g3, v3))
for (g1, v1), (g2, v2) in itertools.combinations_with_replacement(lib, 2):
    rec("X2", shift(eq[g1], 0) + shift(eq[g2], 1000) + [(v1, v2 + 1000, 5000)], (g1, v1, g2, v2))
    E2 = [tuple(v1 if x == v2 + 1000 else x for x in e) for e in shift(eq[g2], 1000)]
    rec("XI", shift(eq[g1], 0) + E2, (g1, v1, g2, v2))

print("\nblocks used:", len(blocks), " equality cases among them:", len(eq), " t=%.0fs" % (time.time() - T0))
for g, st in stats.items():
    print("%-3s tested %7d  (discarded: nonlinear %d, F7 %d)  min phi %s  zeros %d  NEGATIVE %d"
          % (g, st["tested"], st["nonlinear"], st["F7"], st["min"][0] if st["min"] else None, st["zeros"], len(st["neg"])))
    if st["min"]:
        print("     argmin:", st["min"][1], st["min"][2])
    for x in st["neg"][:5]:
        print("     NEG:", x)
