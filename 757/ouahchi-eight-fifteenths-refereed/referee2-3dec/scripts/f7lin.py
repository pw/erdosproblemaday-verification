#!/usr/bin/env python3
"""Seat D: can a hypergraph be realised by 3-APs inside a (4,5)-set?  Exact route, own code:
for EVERY middle assignment (no distinct-middle shortcut) solve x_a + x_c = 2 x_b over Q by our
own fraction RREF, take a random integer point of the solution space S, and
  * if it is a valid configuration (distinct points, every 4 points >= 5 distinct distances): ALIVE
  * else take the coincidences seen there and CERTIFY each holds identically on a basis of S: DEAD.
(If a coincidence is not identical on S the random point was special; resample.)"""
import itertools, random
from fractions import Fraction as Fr

rng = random.Random(757)

def nullspace(rows, k):
    M = [[Fr(x) for x in r] for r in rows]
    piv = []; r = 0
    for c in range(k):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]; M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(k) if c not in piv]
    basis = []
    for fc in free:
        v = [Fr(0)] * k; v[fc] = Fr(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis

def coincidences(x, k):
    """list of signed linear relations (as coefficient vectors) that make the point invalid"""
    rel = []
    for a, b in itertools.combinations(range(k), 2):
        if x[a] == x[b]:
            v = [0] * k; v[a] += 1; v[b] -= 1; rel.append(v)
    if rel:
        return rel
    for Q in itertools.combinations(range(k), 4):
        prs = list(itertools.combinations(Q, 2))
        d = {p: x[p[0]] - x[p[1]] for p in prs}
        if len({abs(v) for v in d.values()}) <= 4:
            out = []
            for p, q in itertools.combinations(prs, 2):
                if abs(d[p]) == abs(d[q]):
                    s = 1 if d[p] == d[q] else -1
                    v = [0] * k; v[p[0]] += 1; v[p[1]] -= 1; v[q[0]] -= s; v[q[1]] += s
                    out.append(v)
            return out
    return []

def analyse(edges, k, only=None):
    alive = dead = 0; alive_list = []
    for mids in itertools.product(range(3), repeat=len(edges)):
        if only is not None and mids != only:
            continue
        rows = []
        for e, i in zip(edges, mids):
            b = e[i]; a, c = [v for v in e if v != b]
            r = [0] * k; r[a] += 1; r[c] += 1; r[b] -= 2; rows.append(r)
        B = nullspace(rows, k)
        for attempt in range(20):
            coef = [rng.randint(-10**9, 10**9) for _ in B]
            x = [sum(c * v[i] for c, v in zip(coef, B)) for i in range(k)]
            rel = coincidences(x, k)
            if not rel:
                alive += 1; alive_list.append(mids); break
            if all(sum(r[i] * v[i] for i in range(k)) == 0 for r in rel for v in B):
                dead += 1; break
        else:
            raise RuntimeError("could not decide %s" % (mids,))
    return alive, dead, alive_list

F7 = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6)]
a, d, _ = analyse(F7, 7)
print("F7: assignments %d  alive %d  dead %d" % (a + d, a, d))
# negative control: two edges on a common pair can never be 3-APs of a (4,5)-set
a, d, _ = analyse([(0, 1, 2), (0, 1, 3)], 4)
print("control non-linear pair: alive %d dead %d (expect alive 0)" % (a, d))
# positive control: the 9 APs of the 11-point set O of the 5/9 construction, with their true middles
O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
aps = [(a_, b_, c_) for a_, b_, c_ in itertools.combinations(O, 3) if a_ + c_ == 2 * b_]
idx = {v: i for i, v in enumerate(O)}
E = [tuple(idx[v] for v in t) for t in aps]
a, d, _ = analyse(E, 11, only=tuple([1] * len(E)))
print("control O (9 APs, true middles): alive %d dead %d (expect alive 1)" % (a, d))
# control: 2-edge path - realisable for some middle choices
a, d, al = analyse([(0, 1, 2), (2, 3, 4)], 5)
print("control path of 2 edges: alive %d dead %d" % (a, d))
# F7 minus one edge (each choice): is the 4-edge remainder realisable? (information only)
for drop in range(5):
    a, d, al = analyse([e for i, e in enumerate(F7) if i != drop], 7)
    print("F7 minus edge %s: alive %d dead %d" % (F7[drop], a, d))
