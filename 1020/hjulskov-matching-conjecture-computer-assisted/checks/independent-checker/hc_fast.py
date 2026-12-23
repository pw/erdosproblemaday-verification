# Same arithmetic as hc_check.gram_weights/assemble, but Kronecker-packed products of the small hint polynomials
# are formed coefficient-wise (code(conv(A,B)) == code(A)*code(B) exactly), and the packed integer is rebuilt
# only where Lean reads digits. Checked against the reference path entry by entry (see logs/fastcheck.log).
import hc_check as H
from collections import defaultdict
BITS = H.BITS; HALF = H.HALF

def todict(z):
    d = {}; i = 0
    while z != 0:
        y = H.upperPart(z); x = z - (y << BITS)
        if x: d[i] = x
        z = y; i += 1
    return d
def code(d): return sum(x << (BITS * i) for i, x in d.items())
def conv(A, B, C):
    for i, a in A.items():
        for j, b in B.items():
            C[i + j] += a * b
def pdigit(s, d, l):
    D = {}
    for i, x in l:
        if H.degree(s, i) <= d: D[i] = D.get(i, 0) + x
    return D, sum(abs(x) for i, x in l if H.degree(s, i) <= d)

def gram_weights(s, d, ds, free, mats):
    w = [pdigit(s, d, free[i]) if i < len(free) else ({}, 0) for i in range(6)]
    for bi, n in enumerate(ds):
        ent = [pdigit(s, d, l) for l in mats[bi]] if bi < len(mats) else []
        rd = lambda i: ent[i] if i < len(ent) else ({}, 0)
        for i in range(n):
            for j in range(i + 1):
                C = defaultdict(int); bd = 0
                for k in range(n):
                    a = rd(i * n + k); b = rd(j * n + k)
                    conv(a[0], b[0], C); bd += a[1] * b[1]
                if j < i:
                    for t in C: C[t] *= 2
                    bd *= 2
                w.append((dict(C), bd))
    return w

def assemble(g, d, ds, free, mats, cols, vals):
    s = g[0]
    W = []
    for D, pb in gram_weights(s, d, ds, free, mats):
        mb = H.size(H.pread(s, d + d, code(D))) if pb < HALF else pb
        W.append((D, pb, mb))
    vd = [todict(v[0]) for v in vals]
    rows = []
    for col in cols:
        C = defaultdict(int); bound = 0; err = 0; ok = True
        for (bid, brows) in col:
            M = defaultdict(int); mpb = 0; mb = 0
            for r in brows:
                if r < len(W):
                    for t, x in W[r][0].items(): M[t] += x
                    mpb += W[r][1]; mb += W[r][2]
            if bid < len(vals): v = vals[bid]; V = vd[bid]
            else: v = H.ZERO; V = {}
            conv(M, V, C); bound += mpb * v[1]; err += mb * v[2]; ok = ok and v[3]
        # Ball.literal 0 start: z 0, bound 0, err 0, ok true
        rows.append((code(C), bound, err, ok))
    return rows

def install():
    H.gram_weights = gram_weights; H.assemble = assemble
