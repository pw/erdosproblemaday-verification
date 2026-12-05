# Seat D (2026-12-05): independent check of Dhir's F_e(3,3;4) <= 483 certificate.
# Graph built from the PAPER's Definition 7 and Theorem 2(b) (my own class enumeration, my own discrete log),
# labels i <-> [theta^i] (nu=2, theta=1+3t) only used to READ the certificate file.
# usage: python3 -I q483.py CERT MODE [dscale]   MODE in {combi, blocks:<r,r,..|all>, eigsh}
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import sys, time, itertools, json
sys.path.insert(0, "/home/exedev/MathDyad/subs-1205/D582/ours"); import site; sys.path.append(site.getusersitepackages())
from fractions import Fraction as F
import fblock
p, e0, nu = 277, 6, 2
H = sorted({pow(x, e0, p) for x in range(1, p)}); Hs = set(H); k = len(H)
assert k == 46 and (p - 1) % k == 0 and (p - 1) // k == e0 and p - 1 in Hs
sumfree = not any((a + b) % p in Hs for a in H for b in H)
def canon(x):
    a, b = x; return min(((h * a) % p, (h * b) % p) for h in H)
def det(x, y): return (x[0] * y[1] - x[1] * y[0]) % p
# --- all classes from Definition 7
classes = sorted({canon((a, b)) for a in range(p) for b in range(p) if (a, b) != (0, 0)})
assert len(classes) == (p + 1) * e0 == 1668
# --- labels: theta^i in F_p[t]/(t^2 - nu)
def mul(x, y): return ((x[0] * y[0] + nu * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)
assert all(pow(nu, (p - 1) // 2, p) == p - 1 for _ in [0]), "nu must be a non-residue"
lab = []; t = (1, 0)
for i in range(1668): lab.append(canon(t)); t = mul(t, (1, 3))
assert len(set(lab)) == 1668 and set(lab) == set(classes), "labels not a bijection onto classes"
cid = {c: i for i, c in enumerate(lab)}           # class -> label
# --- discrete log base 5
ind = {}; v = 1
for j in range(p - 1): ind[v] = j; v = v * 5 % p
assert len(ind) == p - 1
PAIRS = {(3, 0), (4, 0), (4, 1), (5, 1), (9, 0), (10, 1), (11, 1)}
def inW(cl):
    a, b = cl
    if a * b % p == 0: return False
    return ((ind[a * b % p]) % 12, ind[a] % 2) in PAIRS
Wcls = [c for c in classes if inW(c)]
Wset = {cid[c] for c in Wcls}
cert = sys.argv[1]; mode = sys.argv[2]; dscale = F(sys.argv[3]) if len(sys.argv) > 3 else F(1)
removed = set(); tris_in = []; dl = []; matrix = None
for line in open(cert):
    tk = line.split()
    if not tk or tk[0].startswith('#'): continue
    if tk[0] == 'removed': removed |= {int(x) for x in tk[1:]}
    elif tk[0] == 'matrix': matrix = tuple(int(x) for x in tk[1:])
    elif tk[0] == 'D': dl.append((int(tk[1]), int(tk[2]), F(tk[3])))
    elif tk[0][0].isdigit() and len(tk) == 4: tris_in.append((int(tk[0]), int(tk[1]), int(tk[2]), F(tk[3])))
Vcert = set(range(1668)) - removed
print("sum-free H:", sumfree, "| |W| from Thm 2(b) =", len(Wset), "| cert vertex set == W:", Vcert == Wset, "| matrix line", matrix)
V = sorted(Wset)
# --- adjacency (my own, Definition 7) on W
adj = {i: set() for i in V}
for i, j in itertools.combinations(V, 2):
    if det(lab[i], lab[j]) in Hs: adj[i].add(j); adj[j].add(i)
edges = [frozenset((i, j)) for i in V for j in adj[i] if i < j]
tris = [frozenset((a, b, c)) for a in V for b in adj[a] if b > a for c in adj[a] & adj[b] if c > b]
degs = sorted({len(adj[i]) for i in V})
print("W: vertices", len(V), "edges", len(edges), "triangles", len(tris), "degrees", degs)
def find_k4(adjl, verts):
    for a in verts:
        for b in adjl[a]:
            if b <= a: continue
            com = sorted(adjl[a] & adjl[b])
            for x, c in enumerate(com):
                for d in com[x + 1:]:
                    if d in adjl[c]: return (a, b, c, d)
    return None
# --- pi = tau_144: [(x1,x2)] -> [(144 x1, 144^{-1} x2)]  (my own reading of Lemma 12)
u = 144; ui = pow(u, -1, p)
assert matrix == (144, 0, 0, ui), "file's matrix differs from tau_144"
pi = {i: cid[canon((u * lab[i][0] % p, ui * lab[i][1] % p))] for i in range(1668)}
# automorphism of the whole Q(277,6) (check on all pairs) and preserves W
QA = all((det(lab[i], lab[j]) in Hs) == (det(lab[pi[i]], lab[pi[j]]) in Hs) for i in range(0, 1668, 7) for j in range(1668))
q = 1; x = pi[V[0]]
while x != V[0]: x = pi[x]; q += 1
print("pi preserves adjacency (rows i%7==0 x all j):", QA, "| pi(W)=W:", {pi[i] for i in V} == Wset, "| order on a vertex:", q)
pe = lambda ed: frozenset(pi[z] for z in ed)
reps, idx = fblock.orbit_index(edges, pe, 69)
print("edge orbits:", len(reps), "(all free, length 69)")
# triangle orbits
tset = set(tris); seen = {}; short = []
for T in tris:
    if T in seen: continue
    orb = [T]; X = pe(T)
    while X != T: orb.append(X); X = pe(X)
    for X in orb: seen[X] = len(orb)
    if len(orb) != 69: short.append((len(orb), sorted(T)))
from collections import Counter
print("triangle orbit lengths:", Counter(seen[T] for T in tris), "short orbits:", len(short), short[:2])
def pw(v, n):
    for _ in range(n): v = pi[v]
    return v
print("short-orbit triangles are {v, pi^23 v, pi^46 v}:", all(frozenset(T) == frozenset((T[0], pw(T[0], 23), pw(T[0], 46))) for _, T in short))
# --- expand the certificate
tri_w = {}
for (a, b, c, w) in tris_in:
    T = frozenset((a, b, c)); assert T in tset, ("listed triple not a triangle of W", a, b, c)
    X = T
    for _ in range(69):
        assert X not in tri_w, "triangle orbits overlap / short"; tri_w[X] = w; X = pe(X)
    assert X == T
dval = {}
for (a, b, d) in dl:
    E = frozenset((a, b)); assert E in idx, ("D pair not an edge of W", a, b)
    X = E
    for _ in range(69):
        assert X not in dval; dval[X] = d * dscale; X = pe(X)
missing = [T for T in tris if T not in tri_w]
print("listed triangle orbits", len(tris_in), "-> triangles", len(tri_w), "| unweighted triangles", len(missing),
      "all in short orbits:", all(seen[T] != 69 for T in missing), "| D orbits", len(dl), "-> edges", len(dval), "== |E|:", len(dval) == len(edges))
ws = [w for w in tri_w.values()]; ds = list(dval.values())
print("w range [%s, %s], #neg orbits %d | d range [%s, %s]" % (float(min(ws)), float(max(ws)), sum(1 for (_, _, _, w) in tris_in if w < 0), float(min(ds)), float(max(ds))))
Sd = sum(ds); Sw3 = 3 * sum(ws)
print("(ii): sum d = %s (%.12f)   3 sum w = %s (%.12f)   holds: %s   ratio %.12f" % (Sd, float(Sd), Sw3, float(Sw3), Sd <= Sw3, float(Sd / Sw3)))
if mode == "combi":
    t0 = time.time(); print("K4 in W:", find_k4(adj, V), "(%.1fs)" % (time.time() - t0))
    # positive control: add edge x-w where {u,v,w} triangle, x adjacent to u,v but not w
    T = sorted(tris[0]); a, b, c = T
    xx = next(z for z in adj[a] & adj[b] if z != c and z not in adj[c])
    adj2 = {i: set(s) for i, s in adj.items()}; adj2[xx].add(c); adj2[c].add(xx)
    print("PC added edge %d-%d: K4 found =" % (xx, c), find_k4(adj2, V))
    sys.exit(0)
c = fblock.assemble(tri_w, dval, idx, 69)
m = len(reps); SC = 10**12 * dscale.denominator
if mode.startswith("blocks"):
    from multiprocessing import Pool
    C, Si, err = fblock.trig_table(69)
    spec = mode.split(":")[1]; rs = list(range(35)) if spec == "all" else [int(z) for z in spec.split(",")]
    pert = len(sys.argv) > 4 and sys.argv[4] == "perturb"
    def wk(r): return fblock.prove_block(69, m, c, SC, C, Si, r, perturb=pert)
    t0 = time.time()
    with Pool(3) as pool: res = pool.map(wk, rs, chunksize=1)
    for R in sorted(res, key=lambda R: R["mu"])[:6]: print("  ", R)
    print("BLOCKS %d/%d PROVED PD (m=%d, q=69, trig err %.1e, dscale %s, perturb %s) min float eig %.6e at r=%d, %.0fs"
          % (sum(R["ok"] for R in res), len(res), m, err, dscale, pert, min(R["mu"] for R in res),
             min(res, key=lambda R: R["mu"])["r"], time.time() - t0))
    # normalised slack lower bound: lambda_min(A) >= min_r sigma_r (proved); slack >= that / max A_ee
    if all(R["ok"] for R in res) and len(res) == 35:
        print("proved lambda_min(A) >= %.6e ; max A_ee = %.6f ; slack(normalised) >= %.4e" % (min(R["sigma"] for R in res), float(2 * max(ds)), min(R["sigma"] for R in res) / float(2 * max(ds))))
if mode == "eigsh":
    import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
    eid = {E: n for n, E in enumerate(edges)}; rows = []; cols = []; vals = []
    for E in edges: rows.append(eid[E]); cols.append(eid[E]); vals.append(2 * float(dval[E]))
    for T, w in tri_w.items():
        x, y, z = sorted(T); es = [eid[frozenset((x, y))], eid[frozenset((x, z))], eid[frozenset((y, z))]]
        for e1 in es:
            for f1 in es:
                if e1 != f1: rows.append(e1); cols.append(f1); vals.append(3 * float(w))
    A = sp.csr_matrix((vals, (rows, cols)), shape=(len(edges),) * 2)
    print("full A: order", A.shape[0], "nnz", A.nnz, "symmetric:", abs(A - A.T).max() == 0)
    lam = sl.eigsh(A, k=1, sigma=-1.0, which='LM', return_eigenvectors=False)
    print("eigsh (shift-invert, float) lambda_min(A) ~", lam)
