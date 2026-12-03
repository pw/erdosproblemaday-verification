"""One concrete Theorem 2.4 instance: Lemma 2.3 lift of Q4 with Z/p voltages (p=5) nonzero on all 24 squares and
on both Hamilton cycles of the paper's decomposition -> girth>=6 quartic bipartite graph H with a Hamilton
decomposition; then Thm 2.2's Z/4 cover of H. Check: girth, 4-edge-connectivity, HD of H (SAT), no HD of the cover (UNSAT)."""
import random, itertools, networkx as nx, sys, time
from hd_sat import hamilton_decomposition
p = int(sys.argv[1]) if len(sys.argv) > 1 else 5
pa = [0,1,3,2,6,4,5,7,15,11,9,13,12,14,10,8]; pb = [0,2,10,11,3,7,6,14,15,13,5,1,9,8,12,4]
Q = sorted({(min(u, u ^ (1 << i)), max(u, u ^ (1 << i))) for u in range(16) for i in range(4)})
Qi = {e: k for k, e in enumerate(Q)}
def signed(cyc):  # signed incidence of a closed vertex sequence on Q edges oriented min->max
    v = [0] * 32
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        v[Qi[(min(a, b), max(a, b))]] += 1 if a < b else -1
    return v
G = nx.Graph(Q); squares = [c for c in nx.simple_cycles(G, length_bound=4) if len(c) == 4]
cons = [signed(c) for c in squares] + [signed(pa), signed(pb)]
print('squares', len(squares), 'constraints', len(cons))
rng = random.Random(585)
for tries in range(100000):
    vol = [rng.randrange(p) for _ in range(32)]
    if all(sum(a * b for a, b in zip(c, vol)) % p for c in cons): break
print('voltages found after', tries + 1, 'tries')
E = sorted({(min(u * p + z, v * p + (z + vol[Qi[(u, v)]]) % p), max(u * p + z, v * p + (z + vol[Qi[(u, v)]]) % p)) for (u, v) in Q for z in range(p)})
H = nx.Graph(E); n = 16 * p
print('H: n', H.number_of_nodes(), 'm', H.number_of_edges(), 'girth', nx.girth(H), 'bipartite', nx.is_bipartite(H), 'edge-conn', nx.edge_connectivity(H))
st = hamilton_decomposition(n, E); print('H Hamilton decomposition:', st[0])
# Thm 2.2 cover of H: orient left->right by bipartition, volt 1 on e, 2 on f
L, R = nx.bipartite.sets(H)
Eo = [(a, b) if a in L else (b, a) for a, b in E]
results = []
for trial in range(3):
    e, f = rng.sample(range(len(Eo)), 2)
    C = []
    for k, (a, b) in enumerate(Eo):
        w = 1 if k == e else 2 if k == f else 0
        for z in range(4): C.append((a * 4 + z, b * 4 + (z + w) % 4))
    C = sorted((min(x, y), max(x, y)) for x, y in C); K = nx.Graph(C)
    t = time.time(); r = hamilton_decomposition(4 * n, C)
    results.append(r[0])
    print('cover', trial, 'n', K.number_of_nodes(), 'girth', nx.girth(K), 'connected', nx.is_connected(K), 'edge-conn', nx.edge_connectivity(K), 'HD:', r[0], 'iters', r[3], round(time.time() - t, 1), 's', flush=True)
sys.exit(0 if st[0] == 'SAT' and all(x == 'UNSAT' for x in results) else 1)
