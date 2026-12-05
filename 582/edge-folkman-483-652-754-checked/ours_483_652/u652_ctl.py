# Seat D (2026-12-05): independent check of Uyar's F_e(3,3;4) <= 652 (Zenodo 24765044).
# Graph from the PAPER's Section 2 text; apex neighbourhood = the 60-set in the author's candidates.py (claimed = LRX sec 3.3).
# usage: python3 -I u652.py WEIGHTS MODE      MODE in {combi, eig, prove:<r,..>}
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import sys, itertools, time
import site; sys.path.append(site.getusersitepackages())
from collections import Counter
n = 785
S = set(); g = 1
while True:
    S.add(g); g = g * 53 % n
    if g == 1: break
assert len(S) == 156 and n - 1 in S
a13 = pow(53, 12, n); assert pow(a13, 13, n) == 1 and a13 != 1
dele = {(pow(53, 12 * i + e, n) + 157 * j) % n for e in (0, 4) for i in range(13) for j in range(5)} | {0, 157, 314, 471}
base = sorted(set(range(n)) - dele)
NAPEX = {x for x in range(62) if x % 3 != 2} | {63, 66, 69, 201, 204, 207, 210, 213, 216, 219, 222, 225, 416, 419, 422, 630, 642, 645}
assert len(NAPEX) == 60
AP = n                                   # apex label
bset = set(base)
adj = {v: {u for u in base if (u - v) % n in S} for v in base}
hood = NAPEX & bset
adj[AP] = set(hood)
for v in hood: adj[v].add(AP)
V = base + [AP]
bedges = [frozenset((u, v)) for u in base for v in adj[u] if v != AP and u < v]
btris = [frozenset((x, y, z)) for x in base for y in adj[x] if y != AP and y > x for z in adj[x] & adj[y] if z != AP and z > y]
aedges = [frozenset((AP, v)) for v in hood]
atris = [frozenset((AP, u, v)) for u in hood for v in adj[u] & hood if v > u]
print("base vertices", len(base), "base edges", len(bedges), "base triangles", len(btris), "| apex degree", len(hood),
      "apex triangles", len(atris), "| total V", len(V), "E", len(bedges) + len(aedges), "T", len(btris) + len(atris))
print("every step not = 0 mod 5:", all(s % 5 for s in S), "| a13 mod 5 =", a13 % 5, "| deleted set a-invariant:", {a13 * x % n for x in dele} == dele)
mode = sys.argv[2]
def find_k4(adjl, verts):
    for x in verts:
        for y in adjl[x]:
            if y <= x: continue
            com = sorted(adjl[x] & adjl[y])
            for i, c in enumerate(com):
                for d in com[i + 1:]:
                    if d in adjl[c]: return (x, y, c, d)
    return None
cls = lambda e: tuple(sorted({x % 5 for x in e}))
if mode == "combi":
    t0 = time.time(); print("K4 in G652 (incl. apex):", find_k4(adj, V), "%.1fs" % (time.time() - t0))
    T = sorted(btris[0]); x0 = next(z for z in adj[T[0]] & adj[T[1]] if z != T[2] and z not in adj[T[2]])
    adj2 = {k: set(s) for k, s in adj.items()}; adj2[x0].add(T[2]); adj2[T[2]].add(x0)
    print("PC added edge %d-%d: K4 =" % (x0, T[2]), find_k4(adj2, V))
    # ---- apex step: for every 10-bit mask on the class pairs, either a base triangle is monochromatic, or the
    # apex edges admit no colouring (2-SAT, solved by brute-force unit propagation over components) ----
    pairs = list(itertools.combinations(range(5), 2)); assert len(pairs) == 10
    tri_cls = Counter(tuple(sorted(cls(frozenset(pq)) for pq in itertools.combinations(sorted(t), 2))) for t in btris)
    hood_l = sorted(hood); hedges = [(u, v) for u in hood_l for v in adj[u] & hood if v > u]
    def sat(colour):
        # implication graph; literal (v, b) means y_v = b. edge uv with colour c forbids y_u=c & y_v=c: (y_u=c) -> (y_v=1-c)
        idx = {v: i for i, v in enumerate(hood_l)}; N2 = 2 * len(hood_l); G = [[] for _ in range(N2)]
        lit = lambda v, b: 2 * idx[v] + b
        for (u, v) in hedges:
            c = colour[cls(frozenset((u, v)))]
            G[lit(u, c)].append(lit(v, 1 - c)); G[lit(v, c)].append(lit(u, 1 - c))
        # 2-SAT unsat iff some x and not-x in same SCC; use simple reachability (60 vars)
        def reach(s):
            seen = {s}; st = [s]
            while st:
                z = st.pop()
                for w in G[z]:
                    if w not in seen: seen.add(w); st.append(w)
            return seen
        R = [reach(s) for s in range(N2)]
        return not any((s ^ 1) in R[s] and s in R[s ^ 1] for s in range(N2))
    mono_masks = unsat = sat_masks = 0; bad = []
    for mask in range(1024):
        colour = {pq: (mask >> i) & 1 for i, pq in enumerate(pairs)}
        mono = any(len({colour[c] for c in tc}) == 1 for tc in tri_cls)
        if mono: mono_masks += 1; continue
        if sat(colour): sat_masks += 1; bad.append(mask)
        else: unsat += 1
    print("class-triangle types in base:", len(tri_cls), "| masks with a mono base triangle:", mono_masks,
          "| masks with apex 2-SAT UNSAT:", unsat, "| masks with an avoiding completion (would refute):", sat_masks, bad[:5])
    # negative control: drop the apex-internal edges (no apex triangles) -> every non-mono mask must become SAT
    hsave = hedges; hedges = []
    print("NC (apex triangles removed): masks SAT =", sum(1 for mask in range(1024) if not any(len({((mask >> pairs.index(c)) & 1) for c in tc}) == 1 for tc in tri_cls) and sat({pq: (mask >> i) & 1 for i, pq in enumerate(pairs)})))
    hedges = hsave
    sys.exit(0)
# ---------------- weights, orbits, Fourier blocks of Q = H + 2I - 49 Delta ----------------
import numpy as np, mpmath
move = lambda e: frozenset(a13 * x % n for x in e)
eidx = {}; ereps = []
for e in sorted(bedges, key=lambda e: tuple(sorted(e))):
    if e in eidx: continue
    k = len(ereps); ereps.append(e); f = e
    for i in range(13):
        assert f not in eidx; eidx[f] = (k, i); f = move(f)
    assert f == e
m = len(ereps)
def canon(T):        # the author's canonical form: min over the three edge frames (orbit invariant, proved in notes)
    forms = []
    for ed in itertools.combinations(sorted(T), 2):
        r = eidx[frozenset(ed)][1]; f = pow(a13, (-r) % 13, n)
        forms.append(tuple(sorted(f * x % n for x in T)))
    return min(forms)
tr_orb = {}
for T in btris: tr_orb.setdefault(canon(T), []).append(T)
assert all(len(v) == 13 for v in tr_orb.values())
reps = sorted(tr_orb)
Wl = [int(z) for z in open(sys.argv[1]).read().split()]
print("edge orbits", m, "| triangle orbits", len(reps), "| weights", len(Wl), "| negative", sum(w < 0 for w in Wl), "| range", min(Wl), max(Wl))
assert len(Wl) == len(reps)
Wt = {}
for R_, w in zip(reps, Wl):
    for T in tr_orb[R_]: Wt[T] = w
# templates vanish on H, sanity: x^T H x = sum_t W_t (3 (sum x)^2 - sum x^2)
def xHx(x): return sum(w * (3 * sum(x[e] for e in itertools.combinations(sorted(T), 2)) ** 2 - 3) for T, w in Wt.items())
hc = [c for c in itertools.permutations(range(1, 5)) if c[0] < c[-1]]
templ = []
for c in hc:
    cyc = (0,) + c; red = {tuple(sorted(pq)) for pq in zip(cyc, cyc[1:] + cyc[:1])}
    templ.append({tuple(sorted(e)): (1 if cls(e) in red else -1) for e in bedges})
print("12 templates? ", 2 * len(hc), "| x^T H x on the 6 cycle templates:", [xHx(t) for t in templ])
# class sizes
csz = Counter(cls(e) for e in bedges); print("class sizes /13:", sorted(v // 13 for v in csz.values()))
c = {}
def add(key, v): c[key] = c.get(key, 0) + v
for T, w in Wt.items():
    es = [frozenset(ed) for ed in itertools.combinations(sorted(T), 2)]
    for e in es:
        (ka, i) = eidx[e]
        if i == 0: add((ka, ka, 0), 2 * w)
        for f in es:
            if f == e: continue
            (kb, j) = eidx[f]
            if i == 0: add((ka, kb, (j - i) % 13), 3 * w)
for ka, e in enumerate(ereps): add((ka, ka, 0), 2 - 49 * csz[cls(e)])   # Q = H + 2I - 49 Delta, Delta = (+)_k (|C_k| I - J)
ecls = [cls(e) for e in ereps]
mpmath.mp.prec = 200
def block(r, scale_bits=None):
    X = np.zeros((m, m)); Y = np.zeros((m, m))
    for (ka, kb, d), v in c.items():
        X[ka, kb] += v * float(mpmath.cos(2 * mpmath.pi * r * d / 13)); Y[ka, kb] += v * float(mpmath.sin(2 * mpmath.pi * r * d / 13))
    if r == 0:
        same = np.array([[ecls[i] == ecls[j] for j in range(m)] for i in range(m)])
        X += 49 * 13 * same
    return X, Y
if mode == "eig":
    from multiprocessing import Pool
    def wk(r):
        X, Y = block(r); B = (X + 1j * Y) / 1e10
        herm = np.abs(B - B.conj().T).max()
        ev = np.linalg.eigvalsh(B)
        return r, herm, ev[:3], ev[-1]
    with Pool(3) as pool:
        for r, herm, lo, hi in pool.map(wk, range(7)):
            print("block r=%d: hermitian err %.1e  lowest eigs of Q_r/1e10: %s  top %.4f" % (r, herm, np.array2string(lo, precision=8), hi), flush=True)
# ---------------- rigorous PD proof of the Fourier blocks of Q (my route) ----------------
# r != 0: B_r = sum_d c(d) w^{rd}; integers C_k,S_k with |C_k - 2^40 cos(2 pi k/13)| <= 1 (mpmath 200-bit enclosure).
# Exact residual R = Xint - sig*2^40 I - Lint Lint^H (L at scale 2^20, limbs of 20 bits, BLAS products exact < 2^53),
# lambda_min(B_true) >= sig - (||R||_inf + trig_err)/2^40.   r == 0: B_0 integer; near-kernel = template span T (rank 5);
# prove B0 + kappa V5 V5^T >= mu I (so y^T B0 y >= mu|y|^2 on T-perp), t^T B0 t >= tau|t|^2 and ||B0 t|| <= beta|t| on T
# (exact 5x5 LDL), and beta^2 < tau*mu  =>  B0 > 0.
from fractions import Fraction as Fr
def ldl_pd(Mx):               # exact: is the symmetric Fraction matrix positive definite?
    A = [[Fr(v) for v in row] for row in Mx]; k_ = len(A)
    for i in range(k_):
        if A[i][i] <= 0: return False
        for j in range(i + 1, k_):
            f = A[j][i] / A[i][i]
            for l in range(i, k_): A[j][l] -= f * A[i][l]
    return True
SH = 20; SC40 = 2**40
def exact_residual_rowsum(Xo, Yo, Lr, Li, sig_int):
    m_ = Lr.shape[0]
    def limbs(Z):
        Z0 = np.mod(Z, 2**SH); Z1 = (Z - Z0) >> SH
        assert np.abs(Z1).max() <= 2**SH
        return Z1.astype(float), Z0.astype(float)
    R1, R0 = limbs(Lr); I1, I0 = limbs(Li)
    def prod(X1, X0, Y1, Y0, s):     # exact rows s of (X Y^T) as object ints
        p11 = (X1[s] @ Y1.T); p10 = (X1[s] @ Y0.T) + 0; p01 = (X0[s] @ Y1.T); p00 = (X0[s] @ Y0.T)
        for z in (p11, p10, p01, p00): assert np.abs(z).max() < 2**53
        o = lambda z: z.astype(np.int64).astype(object)
        return o(p11) * 2**(2 * SH) + (o(p10) + o(p01)) * 2**SH + o(p00)
    worst = 0
    for st in range(0, m_, 64):
        s = slice(st, min(m_, st + 64))
        GR = prod(R1, R0, R1, R0, s) + prod(I1, I0, I1, I0, s)
        GI = prod(I1, I0, R1, R0, s) - prod(R1, R0, I1, I0, s)
        RR = Xo[s] - GR; RI = Yo[s] - GI
        for t_ in range(s.stop - s.start): RR[t_, st + t_] -= sig_int * SC40
        rs = (np.abs(RR) + np.abs(RI)).sum(axis=1)
        worst = max(worst, max(rs))
    return worst
if mode.startswith("prove"):
    from multiprocessing import Pool
    mpmath.mp.prec = 200
    Ci, Si_ = [], []
    for kk in range(13):
        cv = mpmath.cos(2 * mpmath.pi * kk / 13) * SC40; sv = mpmath.sin(2 * mpmath.pi * kk / 13) * SC40
        Ci.append(int(mpmath.nint(cv))); Si_.append(int(mpmath.nint(sv)))
        assert abs(Ci[-1] - cv) < 0.6 and abs(Si_[-1] - sv) < 0.6
    for kk in range(7, 13): Ci[kk] = Ci[13 - kk]; Si_[kk] = -Si_[13 - kk]
    same = np.array([[ecls[i] == ecls[j] for j in range(m)] for i in range(m)])
    absrow = np.zeros(m)
    for (ka, kb, d), v in c.items(): absrow[ka] += abs(v)
    trig_err = 2 * float(absrow.max()) + 1             # row sum of entry errors at scale 2^40 (|err C|,|err S| <= 1)
    # templates in orbit coordinates
    tv = []
    for t in templ:
        tv.append(np.array([t[tuple(sorted(e))] for e in ereps], dtype=np.int64))
    V5 = []
    for v in tv:
        cand = V5 + [v]; Mx = np.array(cand, dtype=float)
        if np.linalg.matrix_rank(Mx) == len(cand): V5.append(v)
    V5 = np.array(V5).T                                    # m x 5
    print("template rank (of 6 cycle templates; their negatives add nothing):", V5.shape[1], flush=True)
    KAP = 10**8
    def wk(r):
        t0 = time.time()
        if r == 0:
            B0 = np.zeros((m, m), dtype=np.int64)
            for (ka, kb, d), v in c.items(): B0[ka, kb] += v
            B0 += 49 * 13 * same
            assert (B0 == B0.T).all()
            Bl = B0 + KAP * (V5 @ V5.T)
            evB0 = np.linalg.eigvalsh(B0.astype(float))[:8]
            Xo = Bl.astype(object) * SC40; Yo = np.zeros((m, m), dtype=np.int64).astype(object)
            Af = Bl.astype(float); terr = 0
        else:
            X = np.zeros((m, m), dtype=object); Y = np.zeros((m, m), dtype=object)
            for (ka, kb, d), v in c.items():
                kk = (r * d) % 13; X[ka, kb] += v * Ci[kk]; Y[ka, kb] += v * Si_[kk]
            Xo, Yo = X, Y; Af = (X.astype(float) + 1j * Y.astype(float)) / SC40; terr = trig_err
            assert all(X[i, j] == X[j, i] and Y[i, j] == -Y[j, i] for i in range(0, m, 37) for j in range(m))
            evB0 = None
        ev = np.linalg.eigvalsh(Af)
        mu = float(ev[0]); sig_int = int(mu * 0.5)
        L = np.linalg.cholesky(Af - sig_int * np.eye(m))
        Lr = np.rint(L.real * 2**SH).astype(np.int64); Li = np.rint(L.imag * 2**SH).astype(np.int64)
        CTL = os.environ.get('CTL', '')                       # erdos 12-05 main seat: controls. perturb/wrongshift still certify a TRUE bound (expected ok); notpd must be rejected
        if CTL == 'perturb': Lr[5, 3] += int(1e-2 * 2**SH)    # one factor entry off by 1e-2
        if CTL == 'wrongshift': sig_int = int(mu * 1.5)       # claim lambda_min >= 1.5 mu with the factor computed at 0.5 mu
        if CTL == 'notpd':                                    # matrix made NOT positive definite (diagonal lowered by 1.5 mu); same factor
            Xo = Xo.copy()
            for i_ in range(m): Xo[i_, i_] -= int(mu * 1.5) * SC40
        res = exact_residual_rowsum(Xo, Yo, Lr, Li, sig_int)
        lower = Fr(sig_int) - Fr(res, SC40) - Fr(int(terr) + 1, SC40)
        return dict(r=r, mu=mu, ev2=float(ev[1]), sigma=sig_int, resid=float(Fr(res, SC40)), lower=float(lower), ok=lower > 0,
                    evB0=None if evB0 is None else [round(z, 4) for z in evB0], secs=round(time.time() - t0))
    rs = [int(z) for z in mode.split(":")[1].split(",")]
    with Pool(3) as pool: out = pool.map(wk, rs, chunksize=1)
    for o_ in out: print(o_, flush=True)
    if 0 in rs:
        B0 = np.zeros((m, m), dtype=np.int64)
        for (ka, kb, d), v in c.items(): B0[ka, kb] += v
        B0 += 49 * 13 * same
        mu0 = Fr([o_ for o_ in out if o_["r"] == 0][0]["lower"])   # proved lambda_min(B0 + kappa V V^T) >= mu0 (float of an exact lower bound, rounded down below)
        mu0 = Fr(int([o_ for o_ in out if o_["r"] == 0][0]["lower"] * 0.999))
        G = (V5.T.astype(object) @ B0.astype(object) @ V5.astype(object)); Gr = V5.T.astype(object) @ V5.astype(object)
        BV = B0.astype(object) @ V5.astype(object); K = BV.T @ BV
        Gf = np.array(G, dtype=float); Grf = np.array(Gr, dtype=float); Kf = np.array(K, dtype=float)
        import scipy.linalg as sla
        tau_f = sla.eigh(Gf, Grf, eigvals_only=True)[0]; beta2_f = sla.eigh(Kf, Grf, eigvals_only=True)[-1]
        tau = Fr(tau_f * 0.99); beta2 = Fr(beta2_f * 1.01)
        okt = ldl_pd([[G[i][j] - tau * Gr[i][j] for j in range(5)] for i in range(5)])
        okb = ldl_pd([[beta2 * Gr[i][j] - K[i][j] for j in range(5)] for i in range(5)])
        print("block 0 template part: tau = %.6f (exact PD: %s), beta^2 = %.6e (exact: %s), mu = %s, beta^2 < tau*mu: %s => B0 > 0: %s"
              % (float(tau), okt, float(beta2), okb, mu0, beta2 < tau * mu0, okt and okb and beta2 < tau * mu0 and mu0 > 0))
