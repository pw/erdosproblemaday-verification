"""Wan Thm 2.2 on B = Q4: for every ordered pair of distinct edges (e,f), the Z/4 voltage cover with
voltage 1 on e, 2 on f (edges oriented even->odd), 0 elsewhere: connected, 4-edge-connected, and NO Hamilton
decomposition (our SAT, lazy cuts, UNSAT). Controls: voltages (1,1) and (1,3) and (2,2) on the same pairs —
the instrument must be able to answer SAT on 64-vertex covers."""
import itertools, networkx as nx, sys
from hd_sat import hamilton_decomposition
Q = [(u, u ^ (1 << i)) for u in range(16) for i in range(4) if bin(u).count('1') % 2 == 0]  # even -> odd
def cover(volt):
    E = []
    for k, (u, v) in enumerate(Q):
        w = volt.get(k, 0)
        for z in range(4): E.append((u * 4 + z, v * 4 + (z + w) % 4))
    return 64, sorted((min(a, b), max(a, b)) for a, b in E)
res = {}
for vf in [(1, 2), (1, 1), (1, 3), (2, 2)]:
    cnt = {'SAT': 0, 'UNSAT': 0, 'disconnected': 0, 'lowconn': 0}
    for e, f in itertools.permutations(range(32), 2):
        n, E = cover({e: vf[0], f: vf[1]})
        G = nx.Graph(); G.add_edges_from(E)
        if G.number_of_nodes() != 64 or len(E) != 128 or not nx.is_connected(G): cnt['disconnected'] += 1; continue
        if nx.edge_connectivity(G) < 4: cnt['lowconn'] += 1
        st = hamilton_decomposition(n, E)[0]; cnt[st] += 1
    res[vf] = cnt; print('voltages', vf, cnt, flush=True)
ok = res[(1, 2)] == {'SAT': 0, 'UNSAT': 992, 'disconnected': 0, 'lowconn': 0}
print('THM 2.2 on Q4, all 992 ordered pairs:', 'HOLDS' if ok else 'FAILS')
sys.exit(0 if ok else 1)
