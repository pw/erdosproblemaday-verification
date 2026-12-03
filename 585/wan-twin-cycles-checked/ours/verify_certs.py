"""Independent checker for ../certs/ours_class_two_hd.json (different code path from the finder):
subspaces re-enumerated by RREF construction; vertices re-coded in annihilator coordinates y_l=<b_l,z>
(b_l a basis of N^perp), edges from the paper's formula; checks exact coverage + Hamilton decomposition.
Exit 0 = all pass, 1 = a failure (printed). Usage: verify_certs.py CERTFILE [--mutate KIND]"""
import json, sys, itertools
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def dot(a, b): return bin(a & b).count('1') & 1
def span(basis):
    S = {0}
    for b in basis: S |= {s ^ b for s in S}
    return frozenset(S)
def rref_subspaces():
    out = []
    for k in range(7):
        for piv in itertools.combinations(range(6), k):
            free = [(r, c) for r in range(k) for c in range(piv[r] + 1, 6) if c not in piv]
            for bits in range(1 << len(free)):
                rows = [1 << piv[r] for r in range(k)]
                for t, (r, c) in enumerate(free):
                    if bits >> t & 1: rows[r] |= 1 << c
                out.append(span(rows))
    return out
def perp(S):
    P = [v for v in range(64) if all(dot(v, s) == 0 for s in S)]
    basis = []
    for v in P:  # greedy basis of the annihilator
        if v not in span(basis): basis.append(v)
    return basis
def main(path, mutate=None):
    certs = json.load(open(path))
    if mutate == 'drop': certs = certs[1:]
    if mutate == 'swap':  # swap two vertices in one Hamilton cycle of the 1024-vertex certificate
        c = [c for c in certs if c['n'] == 1024][0]; c['cycA'][3], c['cycA'][500] = c['cycA'][500], c['cycA'][3]
    if mutate == 'twofactor':  # replace A,B of the Q4 certificate by single 4-cycles (not spanning) -> must fail
        c = [c for c in certs if c['n'] == 16][0]
        c['cycA'] = [[x, 0] for x in (0, 1, 3, 2)] ; c['cycB'] = [[x, 0] for x in (0, 4, 12, 8)]
    if mutate == 'pos':  # positive control: the paper's own Q4 Hamilton decomposition (Thm 2.4) -> must pass
        c = [c for c in certs if c['n'] == 16][0]
        c['cycA'] = [[x, 0] for x in (0,1,3,2,6,4,5,7,15,11,9,13,12,14,10,8)]
        c['cycB'] = [[x, 0] for x in (0,2,10,11,3,7,6,14,15,13,5,1,9,8,12,4)]
    if mutate == 'dup':  # the same Hamilton cycle used twice in the 1024-vertex certificate -> must fail
        c = [c for c in certs if c['n'] == 1024][0]; c['cycB'] = c['cycA']
    want = rref_subspaces()
    got = [span(c['N_basis']) for c in certs]
    fails = []
    if len(want) != 2825: fails.append('rref count %d' % len(want))
    if len(set(want)) != len(want): fails.append('rref repeats')
    if set(got) != set(want) or len(got) != len(set(got)): fails.append('coverage: certs %d distinct %d, missing %d, extra %d' % (len(got), len(set(got)), len(set(want) - set(got)), len(set(got) - set(want))))
    for c, N in zip(certs, got):
        b = perp(N); k = len(b)
        def code(v):  # (x, z-representative) -> (x, y) annihilator coords
            x, z = v; return (x, tuple(dot(bl, z) for bl in b))
        V = [(x, tuple((y >> l) & 1 for l in range(k))) for x in range(16) for y in range(1 << k)]
        E = set()
        for (x, y) in V:
            for i in range(4):
                add = [0] * k
                for l, bl in enumerate(b):
                    s = 0
                    for j in range(i + 1, 4):
                        if bl >> PAIRS.index((i, j)) & 1 and x >> j & 1: s ^= 1
                    add[l] = s
                w = (x ^ (1 << i), tuple(a ^ d for a, d in zip(y, add)))
                E.add(frozenset([(x, y), w]))
        n = len(V)
        if len(E) != 2 * n: fails.append('edge count'); continue
        cyc = []
        for key in ('cycA', 'cycB'):
            order = [code(v) for v in c[key]]
            if len(order) != n or len(set(order)) != n: fails.append('%s not spanning/simple (dimN %d)' % (key, len(N).bit_length() - 1)); break
            es = {frozenset([order[t], order[(t + 1) % n]]) for t in range(n)}
            if len(es) != n or not es <= E: fails.append('%s uses a non-edge (n=%d)' % (key, n)); break
            cyc.append(es)
        else:
            if cyc[0] & cyc[1] or (cyc[0] | cyc[1]) != E: fails.append('not a partition (n=%d)' % n)
    print('certs', len(certs), 'failures', len(fails), fails[:5])
    return 1 if fails else 0
if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None))
