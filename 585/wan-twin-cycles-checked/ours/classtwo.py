"""Class-two quotients F/({0}xN) of the universal group on four involutions (Wan, Sec 3), built OUR way:
z-cosets are reduced against an RREF basis of N (not annihilator coordinates as in the paper);
subspaces of F_2^6 are enumerated by span-closure BFS (not by RREF construction as in the paper)."""
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
BIT = {p: k for k, p in enumerate(PAIRS)}

def all_subspaces(dim=6):
    seen = {frozenset([0])}; frontier = [frozenset([0])]
    while frontier:
        nf = []
        for S in frontier:
            for v in range(1, 1 << dim):
                if v in S: continue
                T = frozenset(S | {s ^ v for s in S})
                if T not in seen: seen.add(T); nf.append(T)
        frontier = nf
    return sorted(seen, key=lambda S: (len(S), sorted(S)))

def basis_of(S):
    basis = []
    for v in sorted(S):
        r = v
        for b in basis:
            r = min(r, r ^ b)
        if r: basis.append(r); basis.sort(reverse=True)
    # reduce to canonical: echelon by highest bit
    return basis

def reducer(basis):
    # build fully reduced echelon basis keyed by leading bit
    piv = {}
    for v in basis:
        r = v
        for lb in sorted(piv, reverse=True):
            if r >> lb & 1: r ^= piv[lb]
        if r:
            lb = r.bit_length() - 1
            for k in list(piv):
                if piv[k] >> lb & 1: piv[k] ^= r
            piv[lb] = r
    def red(z):
        for lb in sorted(piv, reverse=True):
            if z >> lb & 1: z ^= piv[lb]
        return z
    return red

def step(x, z, i):
    """right multiplication by t_i: (x,z)(e_i,0) = (x+e_i, z + sum_{j>i} x_j e_ij)."""
    for j in range(i + 1, 4):
        if x >> j & 1: z ^= 1 << BIT[(i, j)]
    return x ^ (1 << i), z

def cayley(S):
    red = reducer(basis_of(S))
    reps = sorted({red(z) for z in range(64)})
    idx = {}
    for x in range(16):
        for r in reps: idx[(x, r)] = len(idx)
    edges = set()
    for (x, r), u in idx.items():
        for i in range(4):
            x2, z2 = step(x, r, i)
            v = idx[(x2, red(z2))]
            edges.add((min(u, v), max(u, v)))
    return len(idx), sorted(edges), idx
