#!/usr/bin/env python3
"""Exact-integer check of a list of seven-point integral sets (one set per line,
21 distances in row-major upper-triangle order d01..d06,d12..d16,...,d56).
Checks per set: positive integer distances; planar (Gram matrix rank exactly 2, PSD);
no three collinear (16*area^2 != 0 for all 35 triples); no four concyclic (det of the
4x4 squared-distance matrix != 0 for all 35 quadruples); characteristic 1 (every 16*area^2
a perfect square, i.e. rational coordinates exist); primitive (gcd 1); pairwise non-similar.
Then: diameter counts vs Table 2 of arXiv:1312.2318, and twin clusters (two sets sharing a
similar hexagon) with |PP'|^2 computed exactly.
Usage: check7.py <file> [--twins]
"""
import sys, itertools, math
from fractions import Fraction as F
from collections import defaultdict

def idx_pairs(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]

def mat(line, n=7):
    v = list(map(int, line.split()))
    assert len(v) == n * (n - 1) // 2, len(v)
    d = [[0] * n for _ in range(n)]
    for (i, j), x in zip(idx_pairs(n), v):
        d[i][j] = d[j][i] = x
    return d

def rank_frac(M):
    M = [[F(x) for x in r] for r in M]
    r = 0; rows = len(M); cols = len(M[0])
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def det4(M):
    s = 0
    for p in itertools.permutations(range(4)):
        sgn = 1
        for a in range(4):
            for b in range(a + 1, 4):
                if p[a] > p[b]: sgn = -sgn
        t = sgn
        for i in range(4): t *= M[i][p[i]]
        s += t
    return s

def is_sq(x):
    if x < 0: return False
    r = math.isqrt(x); return r * r == x

def is_sq_frac(q):
    q = F(q); return q >= 0 and is_sq(q.numerator) and is_sq(q.denominator)

def heron16(a2, b2, c2):
    return 2 * (a2 * b2 + b2 * c2 + c2 * a2) - a2 * a2 - b2 * b2 - c2 * c2

def check_set(D2, n):
    """D2 = matrix of squared distances (ints or Fractions). Returns dict of facts."""
    G = [[D2[0][i] + D2[0][j] - D2[i][j] for j in range(1, n)] for i in range(1, n)]  # 2*Gram
    rk = rank_frac(G)
    tr = sum(G[i][i] for i in range(n - 1))
    e2 = sum(G[i][i] * G[j][j] - G[i][j] * G[j][i] for i in range(n - 1) for j in range(i + 1, n - 1))
    planar = (rk == 2 and tr > 0 and e2 > 0)
    col = [t for t in itertools.combinations(range(n), 3)
           if heron16(D2[t[0]][t[1]], D2[t[1]][t[2]], D2[t[0]][t[2]]) == 0]
    cyc = [q for q in itertools.combinations(range(n), 4)
           if det4([[D2[a][b] for b in q] for a in q]) == 0]
    char1 = all(is_sq_frac(heron16(D2[a][b], D2[b][c], D2[a][c]))
                for a, b, c in itertools.combinations(range(n), 3) if (a, b, c) not in col)
    nonsq = [(i, j) for i, j in idx_pairs(n) if not is_sq_frac(D2[i][j])]
    return dict(rank=rk, planar=planar, col=col, cyc=cyc, char1=char1, nonsq=nonsq)

def coords(d):
    """rational coordinates for a characteristic-1 set given integer distances d."""
    n = len(d); d01 = d[0][1]
    P = [(F(0), F(0)), (F(d01), F(0))]
    for k in range(2, n):
        x = F(d[0][k] ** 2 + d01 ** 2 - d[1][k] ** 2, 2 * d01)
        y2 = d[0][k] ** 2 - x * x
        y = F(math.isqrt(y2.numerator), math.isqrt(y2.denominator))
        assert y * y == y2
        if k > 2:
            x2, yy2 = P[2]
            if (x - x2) ** 2 + (y - yy2) ** 2 != d[2][k] ** 2: y = -y
            assert (x - x2) ** 2 + (y - yy2) ** 2 == d[2][k] ** 2
        P.append((x, y))
    for i, j in idx_pairs(n):
        assert (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2 == d[i][j] ** 2
    return P

def locate(H, r2):
    """point X with |X-H[k]|^2 = r2[k] for k=0..2 (H non-collinear); exact."""
    (x0, y0), (x1, y1), (x2, y2) = H[:3]
    a1, b1 = 2 * (x1 - x0), 2 * (y1 - y0)
    c1 = r2[0] - r2[1] + x1 * x1 - x0 * x0 + y1 * y1 - y0 * y0
    a2, b2 = 2 * (x2 - x0), 2 * (y2 - y0)
    c2 = r2[0] - r2[2] + x2 * x2 - x0 * x0 + y2 * y2 - y0 * y0
    det = a1 * b2 - a2 * b1
    return ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)

def main():
    fn = sys.argv[1]
    lines = [l for l in open(fn) if l.strip()]
    sets = [mat(l) for l in lines]
    n = 7; bad = []; keys = defaultdict(list); diam = []
    for t, d in enumerate(sets):
        flat = [d[i][j] for i, j in idx_pairs(n)]
        D2 = [[x * x for x in r] for r in d]
        f = check_set(D2, n)
        g = math.gcd(*flat)
        ok = min(flat) > 0 and f['planar'] and not f['col'] and not f['cyc'] and f['char1'] and g == 1
        if not ok: bad.append((t + 1, f, g))
        keys[tuple(sorted(flat))].append(t)
        diam.append(max(flat))
    print(f"sets: {len(sets)}; failing any check: {len(bad)}")
    for b in bad[:20]: print("  FAIL line", b)
    coll = [v for v in keys.values() if len(v) > 1]
    print(f"distinct sorted distance multisets: {len(keys)}; collisions: {len(coll)} {coll[:10]}")
    print(f"min diameter {min(diam)} (line {diam.index(min(diam))+1}); max diameter {max(diam)} (line {diam.index(max(diam))+1})")
    cum = [(k, sum(1 for x in diam if x <= 10 ** k)) for k in range(7, 39)]
    print("cumulative counts by diameter <= 10^k:", cum)
    print("sorted by diameter?", diam == sorted(diam))
    if '--twins' not in sys.argv: return
    # twin clusters: share a similar hexagon
    P = [coords(d) for d in sets]
    hexes = defaultdict(list)
    for t, d in enumerate(sets):
        for om in range(n):
            idx = [i for i in range(n) if i != om]
            fl = [d[idx[a]][idx[b]] for a, b in idx_pairs(6)]
            g = math.gcd(*fl)
            hexes[tuple(sorted(x // g for x in fl))].append((t, om, idx, g))
    twins = []
    for k, grp in hexes.items():
        if len(grp) < 2: continue
        for (tA, oA, iA, gA), (tB, oB, iB, gB) in itertools.combinations(grp, 2):
            if tA == tB: continue
            dA, dB = sets[tA], sets[tB]
            # all vertex bijections iA->iB that make hexagons similar (scale gB/gA ... compare normalized)
            for perm in itertools.permutations(range(6)):
                if all(dA[iA[a]][iA[b]] * gB == dB[iB[perm[a]]][iB[perm[b]]] * gA for a, b in idx_pairs(6)):
                    s = F(gA, gB)  # B-lengths * s = A-lengths
                    H = [P[tA][iA[a]] for a in range(6)]
                    # P' (omitted point of B) in A-frame
                    r2 = [F(dB[oB][iB[perm[a]]]) ** 2 * s * s for a in range(6)]
                    X = locate(H, r2)
                    assert all((X[0] - H[a][0]) ** 2 + (X[1] - H[a][1]) ** 2 == r2[a] for a in range(6))
                    Pp = P[tA][oA]
                    pp2 = (X[0] - Pp[0]) ** 2 + (X[1] - Pp[1]) ** 2
                    pts = H + [Pp, X]
                    D2 = [[(a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for b in pts] for a in pts]
                    f = check_set(D2, 8)
                    rd = [F(math.isqrt(D2[i][j].numerator), math.isqrt(D2[i][j].denominator)) for i, j in idx_pairs(8) if (i, j) not in f['nonsq']]
                    m = 1
                    for x in rd: m = m * x.denominator // math.gcd(m, x.denominator)
                    gi = math.gcd(*[int(x * m) for x in rd])
                    sc = F(m, gi)
                    dm = max(max(int(x * sc) for x in rd), math.isqrt(int(max(D2[i][j] for i, j in f['nonsq']) * sc * sc)))
                    twins.append((tA + 1, tB + 1, pp2, is_sq_frac(pp2), f['col'], f['cyc'], len(f['nonsq']), dm))
    print(f"twin pairs (line A, line B) sharing a similar hexagon: {len(twins)}")
    print("  with |PP'|^2 a rational square:", sum(1 for t in twins if t[3]))
    print("  8-sets with a collinear triple:", sum(1 for t in twins if t[4]), " with a concyclic quadruple:", sum(1 for t in twins if t[5]))
    print("  8-sets in general position with exactly one non-square distance:",
          sum(1 for t in twins if not t[4] and not t[5] and t[6] == 1))
    print("  distinct line pairs:", len({(a, b) for a, b, *_ in twins}))
    for t in sorted(twins, key=lambda t: t[7])[:5]:
        print("  smallest primitive 8-set:", t[0], t[1], "PP'^2 =", t[2], "diameter", t[7])

if __name__ == '__main__':
    main()
