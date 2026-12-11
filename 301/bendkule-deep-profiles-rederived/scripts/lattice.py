#!/usr/bin/env python3
"""B301 referee: independent divisor-lattice propagation for Erdos #301 divisor-block bound.
h_m(t) = |D(m) cap [1,t]| - F_m(t); lower bounds propagated by D(p^e m0) = D(p^(a-1) m0) disjoint-union p^a D(p^(e-a) m0),
so h_m(t) >= h_{p^(a-1) m0}(t) + h_{p^(e-a) m0}(t/p^a); running max (h nondecreasing).
C_M = 1 - delta_M * sum_d h(d) (1/d - 1/d_next)."""
import re, sys, os, glob
from fractions import Fraction as Fr
from functools import lru_cache

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

@lru_cache(None)
def divs(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return tuple(sorted(ds))

def delta(M):
    r = Fr(1)
    for p, e in factor(M).items(): r *= Fr(p - 1, p) / (1 - Fr(1, p ** (e + 1)))
    return r

def at(h, m, t):
    """step value of lower-bound array h (dict d->val over D(m)) at real t."""
    best = 0
    for d in divs(m):
        if d <= t: best = h[d]
        else: break
    return best

def propagate(M, exact):
    """exact: {m: {d: h}} (prefix values). returns {m: {d: lb}} for all m | M."""
    H = {}
    for m in divs(M):  # ascending -> children done first
        fac = factor(m); splits = []
        for p, e in fac.items():
            m0 = m // p ** e
            for a in range(1, e + 1): splits.append((p ** (a - 1) * m0, p ** (e - a) * m0, p ** a))
        ex = exact.get(m, {}); run = 0; lb = {}
        for d in divs(m):
            v = ex.get(d, 0)
            for m1, m2, s in splits:
                v = max(v, at(H[m1], m1, d) + at(H[m2], m2, Fr(d, s)))
            run = max(run, v); lb[d] = run
        H[m] = lb
    return H

def C_of(M, lb):
    D = divs(M); W = Fr(0)
    for i, d in enumerate(D):
        W += lb[d] * (Fr(1, d) - (Fr(1, D[i + 1]) if i + 1 < len(D) else 0))
    return W, 1 - delta(M) * W

def read_his(path, upto=None):
    out = {}
    for line in open(path):
        m = re.match(r"PROF (\d+) (\d+) (\d+)", line)
        if m:
            d, F, h = map(int, m.groups())
            if upto is None or d <= upto: out[d] = h
    return out

def read_ours_out(path, M):
    """d=.. grow|jump F=..  -> h = index - F (prefix check)."""
    prof = {}
    for line in open(path):
        m = re.match(r"\s*d=\s*(\d+)\s+(grow|jump)\s+F=\s*(\d+)", line)
        if m: prof[int(m.group(1))] = int(m.group(3))
    out = {}
    for i, d in enumerate(divs(M)):
        if d not in prof: break
        out[d] = i + 1 - prof[d]
    return out
