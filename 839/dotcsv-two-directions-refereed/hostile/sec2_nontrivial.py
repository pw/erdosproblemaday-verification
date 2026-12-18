#!/usr/bin/env python3
"""Non-vacuous test of Section 2 (7beev2, Erdos #839).

With the theorem's D0 every colour class is a singleton at any size we can enumerate, so the
exhaustive test is vacuous.  Here we colour by the INTERVAL RECORDS ONLY (plus v_{0,0} in full mode),
which gives large classes when q > 8, enumerate every monochromatic solution of
U - V = lambda (W - V) mod p^a, and check each step of the written argument:
  (i)   rho_{j,s}(U)-rho_{j,s}(V) == rho_{j+1,s}(W)-rho_{j+1,s}(V) exactly, all j<a, s<=m
  (ii)  digit identity v_{j,s}(U)-v_{j,s}(V) == v_{j+1,s}(W)-v_{j+1,s}(V) and polynomial identity (3)
  (iii) I = int_0^delta z(1-z) sum (f_W-f_V)^2  <=  4 m q^2 delta^(a+1)   whenever the 3 moments agree
  (iv)  every solution violating the conclusion (W != V mod p^prec) is SEPARATED by the moments
        at the theorem's D0  (i.e. the moment colours of U,V,W are not all equal)
  and report the smallest power-of-two D0 that still separates every violator (slack probe).
"""
import sys, math, argparse
from fractions import Fraction
from collections import defaultdict

ap = argparse.ArgumentParser()
ap.add_argument('--q', type=int, required=True)
ap.add_argument('--m', type=int, default=1)
ap.add_argument('--a', type=int, required=True)
ap.add_argument('--b0', type=int, default=1)
ap.add_argument('--full', action='store_true')
args = ap.parse_args()
q, m, a, b0 = args.q, args.m, args.a, args.b0
p = q ** m; lam = p * b0; pa = p ** a
assert math.gcd(b0, p) == 1
prec = a if args.full else a // 4
if args.full:
    D0thm = 1
else:
    D0thm = 1
    tgt = 2 ** (40 * a) * (16 * m * q * q) ** 2
    lo, hi = 1, 2 ** 60
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** a >= tgt: hi = mid
        else: lo = mid + 1
    D0thm = lo  # = ceil(2^40 (16 m q^2)^(2/a))
lampow = [pow(lam, j, pa) for j in range(a + 1)]
qpow = [q ** s for s in range(m + 1)]

def nums(u):
    return [[(qpow[s] * lampow[j] * u) % pa for s in range(m + 1)] for j in range(a + 1)]

def digits(u):
    n = nums(u)
    return [[(q * n[j][s]) // pa for j in range(a)] for s in range(m)]

def polys(u):  # coefficient list (index k = power of z) for each s
    d = digits(u)
    return [[d[s][a - 1 - k] for k in range(a)] for s in range(m)]

def pmul(x, y):
    r = [0] * (len(x) + len(y) - 1)
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                r[i + j] += xi * yj
    return r

def integ(poly, delta):  # exact int_0^delta poly(z) dz
    return sum(Fraction(c) * delta ** (k + 1) / (k + 1) for k, c in enumerate(poly) if c)

def moments(u, D0):
    delta = Fraction(1, D0)
    tot = [Fraction(0), Fraction(0)]
    for f in polys(u):
        sq = pmul(f, f)
        tot[0] += integ(sq, delta)
        tot[1] += integ([0] + sq, delta)
    return tuple(tot)

def icol(u):
    n = nums(u)
    c = tuple((8 * n[j][s]) // pa for j in range(a + 1) for s in range(m + 1))
    if args.full:
        c = c + (digits(u)[0][0],)
    return c

classes = defaultdict(list)
for u in range(pa):
    classes[icol(u)].append(u)

mod = p ** prec
sols = viol = bad_i = bad_ii = bad_iii = unsep = 0
violators = []
nmomeq = 0
for c, mem in classes.items():
    ms = set(mem)
    for V in mem:
        for W in mem:
            U = (V + lam * (W - V)) % pa
            if U not in ms:
                continue
            sols += 1
            nU, nV, nW = nums(U), nums(V), nums(W)
            for j in range(a):
                for s in range(m + 1):
                    # exact: (nU-nV) - (nW'-nV') over pa must be 0
                    if (nU[j][s] - nV[j][s]) - (nW[j + 1][s] - nV[j + 1][s]) != 0:
                        bad_i += 1
            fU, fV, fW = polys(U), polys(V), polys(W)
            dV, dW = digits(V), digits(W)
            for s in range(m):
                # (3): f_U = (1-z) f_V + z f_W - z^a (v0(W)-v0(V))
                rhs = [0] * (a + 1)
                for k in range(a):
                    rhs[k] += fV[s][k]; rhs[k + 1] += -fV[s][k] + fW[s][k]
                rhs[a] -= dW[s][0] - dV[s][0]
                if rhs != fU[s] + [0]:
                    bad_ii += 1
            if not (U % mod == V % mod == W % mod):
                viol += 1
                violators.append((U, V, W))
            # (iii) when moments agree at D0thm, check I bound
            mU, mV, mW = moments(U, D0thm), moments(V, D0thm), moments(W, D0thm)
            if mU == mV == mW:
                nmomeq += 1
                delta = Fraction(1, D0thm)
                I = Fraction(0)
                for s in range(m):
                    g = [fW[s][k] - fV[s][k] for k in range(a)]
                    I += integ(pmul([0, 1, -1], pmul(g, g)), delta)
                if I > 4 * m * q * q * delta ** (a + 1):
                    bad_iii += 1
                if not (U % mod == V % mod == W % mod):
                    unsep += 1

# slack probe: smallest power-of-two D0 separating every violator
slack = None
if violators:
    for e in range(0, 64):
        D0 = 2 ** e
        if all(not (moments(U, D0) == moments(V, D0) == moments(W, D0)) for U, V, W in violators):
            slack = D0
            break
print(f"q={q} m={m} p={p} a={a} b0={b0} full={args.full} prec=p^{prec} residues={pa} "
      f"interval_classes={len(classes)} max_class={max(len(v) for v in classes.values())} "
      f"mono_solutions(intervals only)={sols} violators(intervals only)={viol} "
      f"rho_identity_failures={bad_i} poly(3)_failures={bad_ii} "
      f"moment_equal_solutions_at_thmD0={nmomeq} I_bound_failures={bad_iii} "
      f"violators_NOT_separated_at_thmD0={unsep} D0thm={D0thm} smallest_pow2_D0_separating_all={slack}")
sys.exit(1 if (bad_i or bad_ii or bad_iii or unsep) else 0)
