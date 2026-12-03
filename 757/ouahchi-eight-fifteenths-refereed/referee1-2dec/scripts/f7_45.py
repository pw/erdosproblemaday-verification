#!/usr/bin/env python3
"""Can F7 = {012,034,056,135,246} occur among the 3-APs of a (4,5)-set?
For every choice of middle in each edge, solve x_a + x_c = 2 x_b symbolically,
then ask whether (i) two points coincide identically, or (ii) some 4 points have
<= 4 distinct |differences| identically on the solution space.
Also, as a control, the same test with a 4-AP-free 'chain' that IS realizable."""
import itertools, sympy as sp

def analyse(edges, npts, require_distinct_middles=True):
    xs = sp.symbols(f"x0:{npts}")
    out = collections_counter = {}
    res = {"total": 0, "distinct_mid": 0, "dead": 0, "alive": []}
    for mids in itertools.product(range(3), repeat=len(edges)):
        res["total"] += 1
        midv = [e[i] for e, i in zip(edges, mids)]
        if require_distinct_middles and len(set(midv)) < len(midv):
            continue
        res["distinct_mid"] += 1
        eqs = []
        for e, i in zip(edges, mids):
            b = e[i]; a, c = [v for v in e if v != b]
            eqs.append(sp.Eq(xs[a] + xs[c], 2 * xs[b]))
        sol = sp.solve(eqs, xs, dict=True)
        assert len(sol) == 1
        sub = sol[0]
        X = [sp.expand(xs[i].subs(sub)) for i in range(npts)]
        dead = False
        for i, j in itertools.combinations(range(npts), 2):
            if sp.simplify(X[i] - X[j]) == 0: dead = True; break
        if not dead:
            for Q in itertools.combinations(range(npts), 4):
                diffs = [sp.expand(X[i] - X[j]) for i, j in itertools.combinations(Q, 2)]
                # count distinct values up to sign identically: d1 == +-d2 identically
                classes = []
                for d in diffs:
                    if not any(sp.expand(d - c) == 0 or sp.expand(d + c) == 0 for c in classes):
                        classes.append(d)
                if len(classes) <= 4: dead = True; break
        if dead: res["dead"] += 1
        else: res["alive"].append((mids, X))
    return res

F7 = [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(2,4,6)]
r = analyse(F7, 7)
print("F7: middle assignments", r["total"], "with distinct middles", r["distinct_mid"], "dead", r["dead"], "alive", len(r["alive"]))
for a in r["alive"][:5]: print("  ALIVE", a)
# control: two edges sharing a vertex (a 'V'), 5 points: should be realizable (alive>0)
V = [(0,1,2),(2,3,4)]
r2 = analyse(V, 5)
print("control V (5 pts, 2 APs sharing a point): distinct_mid", r2["distinct_mid"], "dead", r2["dead"], "alive", len(r2["alive"]))
# negative control: two edges sharing 2 points cannot be linear - (0,1,2),(0,1,3)
r3 = analyse([(0,1,2),(0,1,3)], 4)
print("neg control (non-linear pair):", "distinct_mid", r3["distinct_mid"], "dead", r3["dead"], "alive", len(r3["alive"]))
