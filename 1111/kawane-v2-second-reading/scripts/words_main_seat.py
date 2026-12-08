# Independent check of Theorem 1 Case 2 (Kawane #1111 v2): for odd g = 2k+7 >= 9, the words
# a = (0,1)^k (0,1,2,1,2,0,2), c = (0,1)^k (0,1,0,1,2,0,1) give a proper 3-colouring of N[C] for EVERY graph
# of odd girth g, where D_i gets a_i, S_i gets a_{i+1}, v_i gets c_i. Constraints derived by hand:
# a_i != a_{i+1}, a_i != a_{i+3}, c_i != c_{i+1}, c_i not in {a_{i-1}, a_{i+1}}.
# Second route: build the "universal" type graph (all 2g types + cycle, with every allowed edge) and test the colouring.
# (This graph has more edges than any real graph of odd girth g, so it may contain short odd cycles; it only needs colouring.)
def words(g):
    k = (g - 7) // 2
    return [0, 1] * k + [0, 1, 2, 1, 2, 0, 2], [0, 1] * k + [0, 1, 0, 1, 2, 0, 1]
def ok_constraints(g, a, c):
    return all(a[i] != a[(i+1) % g] and a[i] != a[(i+3) % g] and c[i] != c[(i+1) % g]
               and c[i] not in (a[(i-1) % g], a[(i+1) % g]) for i in range(g))
def universal(g):
    # vertices: ('v',i), ('S',i), ('D',i); edges = every edge allowed in a graph of odd girth g (derived from cycle lengths)
    V = [(t, i) for t in 'vSD' for i in range(g)]
    def nc(x):
        t, i = x
        return {i} if t == 'S' else {(i-1) % g, (i+1) % g}
    E = set()
    for i in range(g):
        E.add((('v', i), ('v', (i+1) % g)))
        E.add((('v', i), ('S', i))); E.add((('v', (i-1) % g), ('D', i))); E.add((('v', (i+1) % g), ('D', i)))
    X = [x for x in V if x[0] != 'v']
    for x in X:
        for y in X:
            if x < y and all(((b - a) % g) in (1, g-1, 3, g-3) for a in nc(x) for b in nc(y)):
                E.add((x, y))
    return V, E
def colour_ok(g, a, c, E):
    col = lambda x: c[x[1]] if x[0] == 'v' else (a[x[1]] if x[0] == 'D' else a[(x[1]+1) % g])
    return all(col(x) != col(y) for x, y in E)
bad = []
for g in range(9, 502, 2):
    a, c = words(g); assert len(a) == g == len(c)
    V, E = universal(g)
    if not (ok_constraints(g, a, c) and colour_ok(g, a, c, E)): bad.append(g)
print("odd g in [9,501] failing:", bad)
# controls: g = 7 with the same words must fail; a corrupted word must fail
a, c = words(7); V, E = universal(7); print("control g=7 words (expected False):", colour_ok(7, a, c, E))
a, c = words(11); a[3] = a[4]; V, E = universal(11); print("control corrupted g=11 (expected False):", colour_ok(11, a, c, E))
# the universal graph really contains odd cycles shorter than g? (it should NOT: sanity of the derived edge rules)
import itertools
def shortest_odd_cycle(V, E):
    adj = {v: set() for v in V}
    for x, y in E: adj[x].add(y); adj[y].add(x)
    best = 10**9
    from collections import deque
    for s in V:
        dist = {s: 0}; par = {s: None}; q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in dist: dist[w] = dist[u] + 1; par[w] = u; q.append(w)
                elif dist[w] == dist[u]: best = min(best, 2 * dist[u] + 1)
    return best
for g in (7, 9, 11, 13):
    V, E = universal(g); print("universal type graph g=%d: |E|=%d, shortest odd closed walk found=%d" % (g, len(E), shortest_odd_cycle(V, E)))
