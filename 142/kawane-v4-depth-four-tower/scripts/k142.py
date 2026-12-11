# K142 independent check of Kawane #142 v4: depth-K side tower + apex-shifted perspective notch.
# Derived from the paper's Sections 2-4 definitions (not from verify_dp1.py):
#   main:  beta_{d+1} = B0(beta_d, f_{d-1})
#   free:  f_d = int S_K + int_0^{1/4} n_a(tau) S_{K-1}(tau) dtau,
#          S_0 = beta_{d-K}, S_k = B_k(S_{k-1}, f_{d-K+k-2})
#   B(b,F;c,s)(w) = 2 int_{phi(w)}^{U(w)} rho  (w<1/4),  int_{max(0,C(w))}^{3/4} b  (w>=1/4)
#   U(w)=c+s(w+1/4), phi=max(0,U-1/4), C(w)=c+s(w-1/4); rho=b on [0,1/4), F on [1/4,1/2)
#   n_a(tau) = |{om in [0,1/8): phi_K(om) <= tau < min(g_a(om),1/4)}|,
#   g_a(om) = ((1-8om)(beta'-kappa om) + 16 om tau_a)/(1+8om), beta'=c_K+kappa/4, tau_a=max(0,beta'+kappa/8-1/4)
# Discretisation: piecewise-constant cell averages (Gauss points per cell), time-domain iteration over d.
import numpy as np, sys, json
from fractions import Fraction as Fr

def make_op(c, s, Q, G=6):
    h = 0.25 / Q; M = 3 * Q
    xg, wg = np.polynomial.legendre.leggauss(G)
    W = (np.arange(M)[:, None] + (xg[None, :] + 1) / 2) * h
    WG = wg / 2
    low = W < 0.25
    U = c + s * (W + 0.25)
    assert U[low].min() >= -1e-15 and U[low].max() <= 0.5 + 1e-15
    L = np.maximum(0.0, U - 0.25)
    Cc = np.maximum(0.0, c + s * (W - 0.25))
    qv = (np.where(low, 2 * (np.maximum(U, .25) - np.maximum(L, .25)), 0.0)) @ WG
    def I(Bc, bv, x):
        x = np.clip(x, 0, 0.75); i = np.minimum((x / h).astype(np.int64), M - 1)
        return Bc[i] + bv[i] * (x - i * h)
    def op(bc, F):
        Bc = np.concatenate([[0.0], np.cumsum(bc) * h])
        Kb = np.where(low, 2 * (I(Bc, bc, np.minimum(U, .25)) - I(Bc, bc, np.minimum(L, .25))),
                      I(Bc, bc, 0.75) - I(Bc, bc, Cc)) @ WG
        return Kb + qv * F
    return op, h, M

def apex_weights(cK, kap, Q, NOM=2_000_000):
    """W_j = int_{tau in cell j, tau<1/4} n_a(tau) dtau (area of N_a in column j), midpoint rule in omega."""
    h = 0.25 / Q
    bp = cK + kap / 4
    assert 0 <= bp <= 0.25 and kap > 0
    ta = max(0.0, bp + kap / 8 - 0.25)
    Wt = np.zeros(Q)
    dom = 0.125 / NOM
    for st in range(0, NOM, 200_000):
        om = (np.arange(st, min(NOM, st + 200_000)) + 0.5) * dom
        a = np.maximum(0.0, bp + kap * om - 0.25)
        g = ((1 - 8 * om) * (bp - kap * om) + 16 * om * ta) / (1 + 8 * om)
        b = np.minimum(g, 0.25)
        ok = b > a
        a, b = a[ok], b[ok]
        # sum_om [clamp(b - x_j,0,h) - clamp(a - x_j,0,h)]
        for x, sg in ((b, 1.0), (a, -1.0)):
            k = np.minimum((x / h).astype(np.int64), Q)       # cell containing x
            full = np.bincount(np.minimum(k, Q), minlength=Q + 1)  # cells strictly below k are fully covered
            above = np.cumsum(full[::-1])[::-1]               # above[j] = #x with k >= j
            cov = np.zeros(Q)
            cov += h * above[1:Q + 1]                         # x in a cell > j -> full h for cell j
            part = np.bincount(np.minimum(k, Q), weights=x - np.minimum(k, Q) * h, minlength=Q + 1)
            cov += part[:Q]
            Wt += sg * cov * dom
    return Wt

def growth(cuts, Q, notch=None, iters=3000, G=6):
    """cuts[0]=main cut, cuts[1..K] side cuts. notch: None, ('w', weights array len Q) for tau-columns."""
    K = len(cuts) - 1
    ops = [make_op(c, s, Q, G)[0] for (c, s) in cuts]
    h = 0.25 / Q; M = 3 * Q
    nw = np.zeros(M)
    if notch is not None:
        nw[:Q] = notch / h          # density of weight per unit tau (cell-avg of n_a)
    betas = [np.ones(M) for _ in range(K + 1)]   # beta_{d-K}..beta_d
    fs = [0.75 for _ in range(K + 1)]            # f_{d-K}..f_d
    hist = []
    for it in range(iters):
        bnew = ops[0](betas[-1], fs[-2])          # beta_{d+1} = B0(beta_d, f_{d-1})
        S = betas[-K] if K >= 1 else None         # S_0 = beta_{d+1-K}
        Sprev = S
        for k in range(1, K + 1):
            Sprev = S
            S = ops[k](S, fs[k - 1])              # f_{d+1-K+k-2} = fs[k-1] since fs[0]=f_{d-K}
        fnew = S.sum() * h + (nw * Sprev).sum() * h
        r = bnew.sum() / betas[-1].sum()
        hist.append(r)
        nrm = bnew.sum() * h
        betas = [x / nrm for x in betas[1:]] + [bnew / nrm]
        fs = [x / nrm for x in fs[1:]] + [fnew / nrm]
    lh = np.array(hist[-300:])
    return lh.mean(), lh.std(), fs, betas

def C_of(lam):
    import math
    return 2 * math.sqrt(2 * math.log2(1 / lam)), 2 * math.sqrt(2 * math.log(1 / lam))

if __name__ == "__main__":
    mode = sys.argv[1]
    Qs = [int(x) for x in sys.argv[2].split(",")]
    v4 = [(Fr(-2383, 10000), Fr(579, 400)), (Fr(-1199, 5000), Fr(14513, 10000)), (Fr(-2371, 10000), Fr(2903, 2000)),
          (Fr(-259, 1250), Fr(3427, 2500)), (Fr(-1249, 10000), Fr(11647, 10000))]
    v4f = [(float(c), float(s)) for c, s in v4]
    for Q in Qs:
        if mode == "er":       # E-R slope 1: beta=1/6 -> c=1/6-1/4
            c = 1 / 6 - 0.25
            print("ER", Q, growth([(c, 1.0), (c, 1.0)], Q, iters=1500)[:2], flush=True)
        if mode == "v2":       # v2 Thm 1B: m=277/200, beta=33/250, his box weights (Q=6000 only)
            m, b = 277 / 200, 33 / 250; c = b - m / 4
            import csv
            hv = {}
            with open(sys.argv[3]) as fh:
                for r in csv.DictReader(fh): hv[int(r['cell_j'])] = int(r['nw_lo_num']) / int(r['nw_den'])
            wv = np.array([hv[j] for j in range(Q)]) * (0.25 / Q)   # column weight = tau-length * column width
            print("v2", Q, growth([(c, m), (c, m)], Q, notch=wv, iters=1500)[:2], flush=True)
        if mode == "v4":
            W = apex_weights(v4f[-1][0], v4f[-1][1], Q)
            r, sd, fs, betas = growth(v4f, Q, notch=W, iters=int(sys.argv[3]) if len(sys.argv) > 3 else 3000)
            print("v4", Q, r, sd, "C2,Cnat", C_of(r), "notch area", W.sum(), flush=True)
        if mode == "v4nonotch":
            print("v4-no-notch", Q, growth(v4f, Q, notch=None, iters=3000)[:2], flush=True)
        if mode == "v4K1":     # same main cut, K=1 using cut_4 with apex notch only (ablation)
            W = apex_weights(v4f[-1][0], v4f[-1][1], Q)
            print("v4-K1(cut0,cut4)", Q, growth([v4f[0], v4f[4]], Q, notch=W, iters=3000)[:2], flush=True)
