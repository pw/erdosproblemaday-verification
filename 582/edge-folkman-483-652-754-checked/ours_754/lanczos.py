# Numeric cross-check independent of the Fourier reduction: smallest eigenvalue of the full sparse M (56462 x 56462),
# and of the principal submatrix M[E'] for G - D.  Floating point: orientation only, not part of the proof.
import json, time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from fractions import Fraction as F
gj = json.load(open("/home/exedev/MathDyad/subs-1205/F582/ours/graph.json")); S = set(gj["S"]); U = gj["U"]; n = 763
exec(open("/home/exedev/MathDyad/subs-1205/F582/ours/weights.py").read())
t0 = time.time()
adj = [set((x + s) % n for s in S) for x in range(n)]
edges = [(a, b) for a in range(n) for b in adj[a] if a < b]; eidx = {e: i for i, e in enumerate(edges)}
wcache = {}
rows, cols, vals = [], [], []
for (a, b) in edges:
    for c in adj[a] & adj[b]:
        if c <= b: continue
        t = (0, (b - a) % n, (c - a) % n); k = tuple(sorted(t))
        if k not in wcache: wcache[k] = float(wfun(k))
        w = wcache[k]
        es = [eidx[(a, b)], eidx[(a, c)], eidx[(b, c)]]
        for i in es:
            for j in es:
                if i != j: rows.append(i); cols.append(j); vals.append(w)
diag = [float(gfun((b - a) % n)) for (a, b) in edges]
N = len(edges)
M = sp.coo_matrix((vals, (rows, cols)), shape=(N, N)).tocsr() + sp.diags(diag)
print("built M: N=%d nnz=%d asym=%.2e (%.0fs)" % (N, M.nnz, abs(M - M.T).max(), time.time() - t0), flush=True)
lam = -12.8536468
def lmin(A):
    v = sla.eigsh(A, k=3, which='SA', tol=1e-10, ncv=120, maxiter=20000, return_eigenvectors=False)
    return sorted(v)
print("full M: 3 smallest eigenvalues", lmin(M), " lambda =", lam, "(%.0fs)" % (time.time() - t0), flush=True)
D = {0, 2, 4, 243, 245, 281, 486, 522, 524}
keep = [i for i, (a, b) in enumerate(edges) if a not in D and b not in D]
M2 = M[keep][:, keep]
print("M[E'] (%d edges): 3 smallest" % len(keep), lmin(M2), "(%.0fs)" % (time.time() - t0), flush=True)
