import json, time, sys
from classtwo import all_subspaces, basis_of, cayley
from hd_sat import hamilton_decomposition
out = []; t0 = time.time(); stats = {}
for k, S in enumerate(all_subspaces()):
    n, E, idx = cayley(S)
    st, A, B, it = hamilton_decomposition(n, E)
    assert st == 'SAT', (k, st)
    inv = {v: key for key, v in idx.items()}
    out.append({'N_basis': basis_of(S), 'dimN': len(S).bit_length() - 1, 'n': n,
                'cycA': [list(inv[v]) for v in A], 'cycB': [list(inv[v]) for v in B], 'sat_iters': it})
    stats[n] = stats.get(n, 0) + 1
json.dump(out, open('../certs/ours_class_two_hd.json', 'w'))
print('all', len(out), 'SAT', stats, 'max iters', max(o['sat_iters'] for o in out), 'secs', round(time.time() - t0, 1))
