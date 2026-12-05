# Rigorous PSD check of the Fourier blocks, derived independently (anchor-x Fourier basis, not the
# paper's midpoint basis). M[(x,s),(y,t)] = c_{s,t}(y-x); block A_j[s,t] = sum_d c_{s,t}(d) w^{jd} + delta(gamma_s - lam).
# Rigour: trig via mpmath interval arithmetic -> dyadic rationals (err < 2^-110); float Cholesky of A - sigma I,
# rounded to dyadic L; exact integer residual R = A_rat - sigma I - L L^H;  ||R||_F + ||A - A_rat||_F < sigma  =>  A > 0.
import sys, time, itertools, json
import numpy as np, mpmath
from fractions import Fraction as F
from multiprocessing import Pool
P = 120; LP = 60; SC = 10**9          # trig grid 2^-120, factor grid 2^-60, decimal scale 1e-9
def setup(n, S, wfun, gfun, lam):
    Sp = sorted(s for s in S if s <= (n - 1) // 2); idx = {s: i for i, s in enumerate(Sp)}; m = len(Sp)
    def eid(a, b):
        d = (b - a) % n
        return (a % n, d) if d in idx else (b % n, (a - b) % n)
    c = {}
    for s in Sp:
        for z in range(n):
            if z in (0, s) or z % n not in S or (z - s) % n not in S: continue
            w = wfun((0, s, z))
            for (x, t) in (eid(0, z), eid(s, z)):
                key = (idx[s], idx[t], x % n); c[key] = c.get(key, F(0)) + w
    for (i, k, d), v in c.items():               # Hermitian structure: c_{s,t}(d) = c_{t,s}(-d)
        assert c.get((k, i, (-d) % n)) == v, "not symmetric"
    diag = [gfun(s) - lam for s in Sp]
    return Sp, m, c, diag
def trig_table(n):
    mpmath.iv.prec = 260
    C, Si, err = [], [], F(0)
    for k in range(n):
        a = 2 * mpmath.iv.pi * k / n
        cv, sv = mpmath.iv.cos(a), mpmath.iv.sin(a)
        out = []
        for v in (cv, sv):
            def exact(t):                     # exact value of an mpmath raw (sign, man, exp, bc) tuple
                sign, man, ex, bc = t; x = F(man) * (F(2) ** ex)
                return -x if sign else x
            lo, hi = exact(v._mpi_[0]), exact(v._mpi_[1]); assert lo <= hi and hi - lo < F(1, 2**200)
            r = round((lo + hi) / 2 * 2**P)
            e = max(abs(lo - F(r, 2**P)), abs(hi - F(r, 2**P)))   # exact: true value in [lo,hi]
            err = max(err, e); out.append(r)
        C.append(out[0]); Si.append(out[1])
    for k in range(1, n):            # exact identities cos(2pi(n-k)/n)=cos, sin(..)=-sin: enforce Hermitian rounding
        if k > n - k: C[k] = C[n - k]; Si[k] = -Si[n - k]
    assert err < F(1, 2**110), err
    return C, Si, float(err)
def build_block(n, m, c, diag, C, Si, j):
    Q = SC * 2**P
    Re = [[0] * m for _ in range(m)]; Im = [[0] * m for _ in range(m)]
    sabs = F(0)
    for (i, k, d), v in c.items():
        vi = v * SC; assert vi.denominator == 1; vi = vi.numerator
        e = (j * d) % n
        Re[i][k] += vi * C[e]; Im[i][k] += vi * Si[e]; sabs += abs(v)
    for i in range(m):
        dv = diag[i] * Q; assert dv.denominator == 1; Re[i][i] += dv.numerator
    return Re, Im, Q, sabs
def check(n, m, c, diag, C, Si, j, lam_shift_note="", perturb=False):
    Re, Im, Q, sabs = build_block(n, m, c, diag, C, Si, j)
    for i in range(m):
        for k in range(m):
            assert Re[i][k] == Re[k][i] and Im[i][k] == -Im[k][i], "rational block not Hermitian"
    Af = (np.array(Re, dtype=float) + 1j * np.array(Im, dtype=float)) / float(Q)
    mu = float(np.linalg.eigvalsh(Af)[0])
    if not mu > 0: return (j, False, mu, "float min eig <= 0")
    sig_int = int(mu / 2 * SC)                       # sigma = sig_int / SC
    if sig_int <= 0: return (j, False, mu, "margin below 1e-9")
    sig = sig_int / SC
    Lf = np.linalg.cholesky(Af - sig * np.eye(m))
    if perturb: Lf[5, 3] += 1e-4
    Lr = np.array([[int(round(x * 2**LP)) for x in row] for row in Lf.real], dtype=object)
    Li = np.array([[int(round(x * 2**LP)) for x in row] for row in Lf.imag], dtype=object)
    GR = (Lr.dot(Lr.T) + Li.dot(Li.T)) * SC          # scale SC*2^120 = Q
    GI = (Li.dot(Lr.T) - Lr.dot(Li.T)) * SC
    sigQ = sig_int * 2**P
    RF2 = 0
    for i in range(m):
        for k in range(m):
            rr = Re[i][k] - (sigQ if i == k else 0) - GR[i, k]; ri = Im[i][k] - GI[i, k]
            RF2 += rr * rr + ri * ri
    # ||A - A_rat||_F <= sum_terms |c| * sqrt2 * 2^-110  <= (2*sabs) * 2^-110  (bound, as integer at scale Q)
    errQ = -(-(2 * sabs * Q).numerator // ((2 * sabs * Q).denominator * 2**110)) + 1
    bound = sigQ - errQ
    ok = bound > 0 and RF2 < bound * bound
    ratio = float(mpmath.sqrt(mpmath.mpf(RF2)) / Q) / sig
    return (j, ok, mu, "sigma=%.3e ||R||_F/sigma=%.2e" % (sig, ratio))
G_ = {}
def worker(j):
    g = G_
    return check(g['n'], g['m'], g['c'], g['diag'], g['C'], g['S'], j)
def run(n, S, wfun, gfun, lam, js, procs=3, label=""):
    t0 = time.time()
    Sp, m, c, diag = setup(n, S, wfun, gfun, lam)
    C, Si, err = trig_table(n)
    G_.update(n=n, m=m, c=c, diag=diag, C=C, S=Si)
    if procs > 1:
        with Pool(procs) as pool: res = pool.map(worker, js, chunksize=1)
    else: res = [worker(j) for j in js]
    nok = sum(r[1] for r in res); worst = min(res, key=lambda r: r[2])
    print("%s n=%d m=%d lam=%s: %d/%d blocks PROVED PD; min float eig of A_j=%.6e at j=%d; trig err=%.1e; %.1fs"
          % (label, n, m, lam, nok, len(res), worst[2], worst[0], err, time.time() - t0), flush=True)
    return res, (Sp, m, c, diag, C, Si)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "controls":
        one = lambda t: F(1); zero = lambda s: F(0)
        for nn, lam, lab in ((7, F("-2.001"), "PC K7 (arrows)"), (5, F("-1.99"), "NC K5 lam=-1.99 (eig -2 exists)"), (5, F("-2.01"), "K5 lam=-2.01")):
            S = set(range(1, nn)); res, _ = run(nn, S, one, zero, lam, list(range((nn + 1) // 2)), procs=1, label=lab)
            NE = nn * (nn - 1) // 2; NT = nn * (nn - 1) * (nn - 2) // 6
            allpd = all(r[1] for r in res)
            print("   Lemma-2 inequality 0 - N*lam < 2T: %s < %s -> %s; certified=%s" % (-NE * lam, 2 * NT, -NE * lam < 2 * NT, allpd and -NE * lam < 2 * NT))
        sys.exit(0)
    # the real certificate
    sys.path.insert(0, "/home/exedev/MathDyad/subs-1205/F582/ours")
    gj = json.load(open("/home/exedev/MathDyad/subs-1205/F582/ours/graph.json")); S = set(gj["S"]); U = gj["U"]; n = 763
    exec(open("/home/exedev/MathDyad/subs-1205/F582/ours/weights.py").read())
    lam = F(sys.argv[2]) if len(sys.argv) > 2 else F("-12.8536468")
    js = list(range(0, 382)) if mode == "all" else [int(x) for x in mode.split(",")]
    res, data = run(n, S, wfun, gfun, lam, js, procs=3, label="CERT")
    bad = [r for r in res if not r[1]]
    for r in sorted(res, key=lambda r: r[2])[:5]: print("   tightest:", r)
    print("   failures:", bad[:5])
    if len(sys.argv) > 3 and sys.argv[3] == "perturb":
        Sp, m, c, diag, C, Si = data
        print("   NC perturbed Cholesky factor at j=0:", check(n, m, c, diag, C, Si, 0, perturb=True))
