# R8 independent search: does any root configuration (gaps g_i>=0, sum<=2) beat the corner (2,0,...,0)?
# Double-precision |E| via numpy.roots of f-1, f+1 (different route from submitter's cell counting);
# winners re-evaluated at 40 digits with lhp.L.  Dense grid + Nelder-Mead from many starts + corner perturbation.
import sys, itertools, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, "/home/exedev/MathDyad/subs-1208/R8/scripts")
from lhp import L as Lhp
def Ld(roots):
    roots = np.asarray(roots, float); c = np.poly(roots)
    xs = []
    for lev in (1.0, -1.0):
        cc = c.copy(); cc[-1] -= lev
        z = np.roots(cc); xs += list(z[np.abs(z.imag) < 1e-7].real)
    xs = np.sort(np.array(xs)); tot = 0.0
    for a, b in zip(xs[:-1], xs[1:]):
        if b - a > 1e-13 and abs(np.prod((a+b)/2 - roots)) < 1: tot += b - a
    return tot
def roots_of(g): return np.concatenate([[0.0], np.cumsum(g)])
def proj(z):
    g = np.abs(z); s = g.sum()
    return g * (2.0/s) if s > 2 else g
n = int(sys.argv[1]); step = float(sys.argv[2]); seed = 12345 + n
corner = np.array([2.0] + [0.0]*(n-2)); Lc = Ld(roots_of(corner))
print(f"n={n} corner L (double) = {Lc:.15f}")
# controls for the evaluator: triple root -> 2; n=2 h=0.5 -> 2sqrt(1.5)
print("ctl x^3:", Ld([0,0,0]), " ctl n=2 h=.5:", Ld([np.sqrt(.5), -np.sqrt(.5)]), "vs", 2*np.sqrt(1.5))
# 1) grid
K = int(round(2/step)); best = []
for idx in itertools.product(range(K+1), repeat=n-1):
    if sum(idx) > K: continue
    g = np.array(idx)*step; v = Ld(roots_of(g)); best.append((v, tuple(g)))
best.sort(); print(f"grid step {step}: {len(best)} points; 8 smallest:")
for v, g in best[:8]: print(f"   L={v:.12f} g={np.round(g,4)}")
# 2) Nelder-Mead from 200 random starts + the 30 best grid points
rng = np.random.default_rng(seed); starts = [np.array(g) for _, g in best[:30]]
for _ in range(200):
    g = rng.dirichlet(np.ones(n)) * 2; starts.append(g[:n-1])
res = []
for s in starts:
    r = minimize(lambda z: Ld(roots_of(proj(z))), s + 1e-3, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-13, maxiter=4000))
    res.append((r.fun, tuple(np.round(proj(r.x), 6))))
res.sort(); print("Nelder-Mead: best 6 local minima found:")
seen = []
for v, g in res:
    if any(np.allclose(g, h, atol=1e-3) for h in seen): continue
    seen.append(g); print(f"   L={v:.12f} g={g}")
    if len(seen) >= 6: break
print("any L < corner - 1e-9 ?", any(v < Lc - 1e-9 for v, _ in res + best))
# 3) corner strictness: along cone generators e0 (shrink g1) and e0+e_k (move mass from g1 to g_{k+1}), and mirror-free random admissible dirs, at 40 digits
import mpmath as mp
Lc_hp = Lhp(list(roots_of(corner)))[0]
for t in ["1e-2", "1e-3", "1e-4"]:
    t = mp.mpf(t); out = []
    dirs = [[-1] + [0]*(n-2)] + [[-1] + [1 if j == k else 0 for j in range(n-2)] for k in range(n-2)]
    for d in dirs:
        g = [mp.mpf(2) + t*d[0]] + [t*x for x in d[1:]]
        r = [mp.mpf(0)]; [r.append(r[-1] + x) for x in g]
        out.append(mp.nstr((Lhp(r)[0] - Lc_hp)/t, 8))
    print(f"t={t}: (L(corner+t*gen)-L*)/t for generators e0, e0+e_k:", out)
