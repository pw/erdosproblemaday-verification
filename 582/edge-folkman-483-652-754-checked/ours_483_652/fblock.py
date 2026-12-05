# Seat D (2026-12-05): rigorous PD prover for a matrix A that is invariant under a permutation pi acting FREELY
# (all orbits of length q) on the index set.  Adapted from seat F's spectral.py (interval trig via mpmath ->
# dyadic rationals; float Cholesky of B_r - sigma I rounded to dyadic L; exact integer residual; Frobenius bound).
# Input: c[(a,b,d)] = A[e_a, pi^d e_b] as exact Fractions (diagonal included as (a,a,0)).
# B_r[a,b] = sum_d c_ab(d) w^{rd}, w = exp(2 pi i/q).  A unitarily similar to (+) conj(B_r) (or B_r; same spectrum
# up to conjugation, B_{q-r} = conj B_r), so A > 0  <=>  B_r > 0 for 0 <= r <= q/2.
import numpy as np, mpmath
from fractions import Fraction as F
P = 120; LP = 60
def trig_table(n):
    mpmath.iv.prec = 260
    C, Si, err = [], [], F(0)
    def exact(t):
        sign, man, ex, bc = t; x = F(man) * (F(2) ** ex)
        return -x if sign else x
    for k in range(n):
        a = 2 * mpmath.iv.pi * k / n
        out = []
        for v in (mpmath.iv.cos(a), mpmath.iv.sin(a)):
            lo, hi = exact(v._mpi_[0]), exact(v._mpi_[1]); assert lo <= hi and hi - lo < F(1, 2**200)
            r = round((lo + hi) / 2 * 2**P)
            err = max(err, abs(lo - F(r, 2**P)), abs(hi - F(r, 2**P))); out.append(r)
        C.append(out[0]); Si.append(out[1])
    for k in range(1, n):
        if k > n - k: C[k] = C[n - k]; Si[k] = -Si[n - k]
    assert err < F(1, 2**110), err
    return C, Si, float(err)

def build_block(q, m, c, SC, C, Si, r):
    Re = [[0] * m for _ in range(m)]; Im = [[0] * m for _ in range(m)]; sabs = F(0)
    for (a, b, d), v in c.items():
        vi = v * SC; assert vi.denominator == 1, "SC does not clear denominators"; vi = vi.numerator
        k = (r * d) % q
        Re[a][b] += vi * C[k]; Im[a][b] += vi * Si[k]; sabs += abs(v)
    for a in range(m):
        for b in range(m):
            assert Re[a][b] == Re[b][a] and Im[a][b] == -Im[b][a], "block not Hermitian"
    return Re, Im, sabs

def prove_block(q, m, c, SC, C, Si, r, perturb=False, shift_frac=0.5):
    Re, Im, sabs = build_block(q, m, c, SC, C, Si, r)
    Qs = SC * 2**P
    Af = (np.array(Re, dtype=float) + 1j * np.array(Im, dtype=float)) / float(Qs)
    mu = float(np.linalg.eigvalsh(Af)[0])
    if not mu > 0: return dict(r=r, ok=False, mu=mu, why="float min eig <= 0")
    sig_int = int(mu * shift_frac * SC)
    if sig_int <= 0: return dict(r=r, ok=False, mu=mu, why="margin below 1/SC")
    Lf = np.linalg.cholesky(Af - (sig_int / SC) * np.eye(m))
    if perturb: Lf[5, 3] += 1e-2
    Lr = np.array([[int(round(x * 2**LP)) for x in row] for row in Lf.real], dtype=object)
    Li = np.array([[int(round(x * 2**LP)) for x in row] for row in Lf.imag], dtype=object)
    # L L^H = (Lr + i Li)(Lr^T - i Li^T) = Lr Lr^T + Li Li^T + i (Li Lr^T - Lr Li^T); scale 2^(2LP)=2^P
    GR = (Lr.dot(Lr.T) + Li.dot(Li.T)) * SC
    GI = (Li.dot(Lr.T) - Lr.dot(Li.T)) * SC
    sigQ = sig_int * 2**P
    RF2 = 0
    for a in range(m):
        for b in range(m):
            rr = Re[a][b] - (sigQ if a == b else 0) - GR[a, b]; ri = Im[a][b] - GI[a, b]
            RF2 += rr * rr + ri * ri
    # ||B_true - B_rat||_F <= sum over terms |c| * |trig err| * sqrt2 <= 2*sabs*2^-110 (scaled by Qs, rounded up)
    t = 2 * sabs * Qs
    errQ = -(-t.numerator // (t.denominator * 2**110)) + 1
    bound = sigQ - errQ
    ok = bound > 0 and RF2 < bound * bound          # ||R||_F + err < sigma  =>  lambda_min(B_true) > 0
    ratio = float(mpmath.sqrt(mpmath.mpf(RF2)) / Qs) / (sig_int / SC)
    return dict(r=r, ok=ok, mu=mu, sigma=sig_int / SC, R_over_sigma=ratio, why="")

def orbit_index(edges, pi_edge, q):
    """edges: list of frozensets; pi_edge: map edge->edge. Returns reps, idx[e]=(a,i) with e = pi^i(rep_a); checks freeness."""
    idx = {}; reps = []
    for e in edges:
        if e in idx: continue
        a = len(reps); reps.append(e); f = e
        for i in range(q):
            assert f not in idx, "orbit not free / repeats"
            idx[f] = (a, i); f = pi_edge(f)
        assert f == e, "pi^q != id on edge"
    assert len(idx) == len(edges)
    return reps, idx

def assemble(tri_w, dval, idx, q):
    """tri_w: dict triangle(frozenset of 3 vertices)->Fraction; dval: dict edge->Fraction.  A_ee = 2d_e, A_ef = 3w_T.
    c[(a,b,d)] = A[e_a, pi^d e_b] is read off the rows of the REPRESENTATIVES only (i == 0); the full sum over all rows
    is also formed and must equal q * c exactly (this checks that A is pi-invariant)."""
    c, cf = {}, {}
    def add(D, key, v): D[key] = D.get(key, F(0)) + v
    for e, v in dval.items():
        a, i = idx[e]; add(cf, (a, a, 0), 2 * v)
        if i == 0: add(c, (a, a, 0), 2 * v)
    for T, w in tri_w.items():
        if w == 0: continue
        x, y, z = sorted(T); es = [frozenset((x, y)), frozenset((x, z)), frozenset((y, z))]
        for e in es:
            for f in es:
                if e == f: continue
                (a, i), (b, j) = idx[e], idx[f]
                key = (a, b, (j - i) % q); add(cf, key, 3 * w)
                if i == 0: add(c, key, 3 * w)
    assert set(c) == set(cf) and all(cf[kk] == q * c[kk] for kk in c), "A is not pi-invariant"
    return c
