"""Our own Hamilton-decomposition finder for 4-regular graphs (Erdos #585, Wan submission g84p8c, 2026-12-03).
Variables a_e: edge e in factor A (else B). Each vertex: exactly 2 A-edges. Lazy subtour cuts:
for each non-spanning component C of A, require some A-edge in delta(C); same for B with negated literals.
Returns ('SAT', cycA, cycB) as cyclic vertex orders, or ('UNSAT', None, None)."""
from pysat.solvers import Cadical153
from itertools import combinations

def components(n, edges, mask_true, assign):
    parent = list(range(n))
    def f(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for idx, (u, v) in enumerate(edges):
        if assign[idx] == mask_true:
            ru, rv = f(u), f(v)
            if ru != rv: parent[ru] = rv
    comps = {}
    for v in range(n): comps.setdefault(f(v), []).append(v)
    return list(comps.values())

def cyc_order(n, edges, assign, side):
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        if assign[idx] == side: adj[u].append(v); adj[v].append(u)
    order = [0]; prev, cur = -1, 0
    while True:
        a, b = adj[cur]
        nxt = a if a != prev else b
        if nxt == 0: break
        order.append(nxt); prev, cur = cur, nxt
    return order

def hamilton_decomposition(n, edges, max_iter=100000):
    inc = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        inc[u].append(idx + 1); inc[v].append(idx + 1)
    assert all(len(l) == 4 for l in inc), "not 4-regular"
    s = Cadical153()
    for l in inc:
        for t in combinations(l, 3):
            s.add_clause([-x for x in t]); s.add_clause(list(t))
    s.add_clause([1])  # symmetry: first edge in A
    vertex_edges = inc
    for it in range(max_iter):
        if not s.solve(): return ('UNSAT', None, None, it)
        m = s.get_model(); assign = [m[i] > 0 for i in range(len(edges))]
        ok = True
        for side in (True, False):
            comps = components(n, edges, side, assign)
            if len(comps) > 1:
                ok = False
                for C in comps:
                    Cs = set(C)
                    cut = sorted({e for v in C for e in vertex_edges[v] if (edges[e-1][0] in Cs) != (edges[e-1][1] in Cs)})
                    s.add_clause(cut if side else [-e for e in cut])
        if ok:
            return ('SAT', cyc_order(n, edges, assign, True), cyc_order(n, edges, assign, False), it)
    return ('TIMEOUT', None, None, max_iter)
