"""Seat A independent re-computation: product-measure weights, safe peeling, exact bound.
Input: pool file from pool.gp (p e o2 o3 a b), where the hit lattice of p is {a k + b l = 0 mod e}.
Usage: python3 weights.py POOLFILE STRATJSON [--mu2 uniform] [--nopeel]
STRATJSON: {"r": ["1line",[kp],[u,v]] | ["2line",[k1,k2],null]} for odd r >= 5 kept at level 1.
"""
import sys, json
from fractions import Fraction as F
from math import gcd

def vr(r, n):
    c = 0
    while n % r == 0: n //= r; c += 1
    return c

def pfac(n):
    out, d = {}, 2
    while d * d <= n:
        while n % d == 0: out[d] = out.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: out[n] = out.get(n, 0) + 1
    return out

args = sys.argv[1:]
pool = [tuple(map(int, l.split())) for l in open(args[0]) if l.strip()]
strat = {int(k): v for k, v in json.load(open(args[1])).items()}
mu2mode = 'paper'
if '--mu2' in args: mu2mode = args[args.index('--mu2') + 1]
nopeel = '--nopeel' in args

# --- local measures, built from the paper's formulas (Lemma 3), exact Fractions
nu4 = {0: F(0), 1: F(1, 16), 2: F(2, 16), 3: F(1, 16)}
nu16 = {y: F(1, 16) for y in range(16)}; nu16[0] = F(0); nu16[8] = F(2, 16)
mu2 = {(k, l): nu4[(k + 3 * l) % 4] * nu16[(14 * k + l) % 16] for k in range(16) for l in range(16)}
if mu2mode == 'uniform':
    mu2 = {(k, l): F(1, 256) for k in range(16) for l in range(16)}
nu3 = {x: (F(0) if x % 3 == 0 else F(1, 6)) for x in range(9)}
nu9 = {y: (F(0) if y == 0 else (F(1, 6) if y % 3 == 0 else F(1, 9))) for y in range(9)}
mu3 = {(k, l): nu3[(k + 2 * l) % 9] * nu9[(k + 4 * l) % 9] for k in range(9) for l in range(9)}
assert sum(mu2.values()) == 1 and sum(mu3.values()) == 1

def infl(mu, side, mod, u, v):
    mass = [F(0)] * mod
    for (k, l), w in mu.items():
        mass[(u * k + v * l) % mod] += w
    return mod * max(mass)

cache = {}
def I(r, side, mu, b, u, v):
    key = (r, b, u % r ** b, v % r ** b)
    if key not in cache: cache[key] = infl(mu, side, r ** b, u, v)
    return cache[key]

rows = []
for (p, e, o2, o3, a, b) in pool:
    rows.append(dict(p=p, e=e, a=a, b=b, fd=pfac(e)))
byp = {r['p']: r for r in rows}

# sanity: the four heavy primes sit on the lines the paper zeroes (up to a unit multiple)
def same_line(u1, v1, u2, v2, mod):
    return any(((t * u1 - u2) % mod == 0 and (t * v1 - v2) % mod == 0) for t in range(1, mod) if gcd(t, mod) == 1)
assert same_line(byp[5]['a'], byp[5]['b'], 1, 3, 4)
assert same_line(byp[17]['a'], byp[17]['b'], 14, 1, 16)
assert same_line(byp[7]['a'], byp[7]['b'], 1, 2, 3)
assert same_line(byp[19]['a'], byp[19]['b'], 1, 4, 9)

# --- safe peeling to the unique maximal stable set; each round peels, per r, the SMALLEST valid j
minj = lambda r: 5 if r == 2 else (3 if r == 3 else 1)
surv = list(rows); rounds = []
while not nopeel:
    peel = {}
    rs = sorted({r for x in surv for r in x['fd']})
    for r in rs:
        jmax = max(x['fd'].get(r, 0) for x in surv)
        for j in range(minj(r), jmax + 1):
            c = sum(1 for x in surv if x['fd'].get(r, 0) >= j)
            if 0 < c < r:
                peel[r] = j; break
    if not peel: break
    rounds.append(peel)
    surv = [x for x in surv if not any(x['fd'].get(r, 0) >= j for r, j in peel.items())]
print('rounds:', len(rounds), [len(r) for r in rounds], 'survivors:', len(surv))
rem = sorted({r for x in surv for r in x['fd'] if r >= 5})
print('odd r >= 5 left:', rem)
assert set(rem) <= set(strat), ('strategy missing for', set(rem) - set(strat))

# --- verify strategy objects
sp = {x['p'] for x in surv}
for r, (kind, ks, s0) in strat.items():
    if r not in rem: continue
    for kp in ks: assert kp in sp and r in byp[kp]['fd'], (r, kp)
    if kind == '2line':
        x1, x2 = byp[ks[0]], byp[ks[1]]
        assert (x1['a'] * x2['b'] - x1['b'] * x2['a']) % r != 0, ('parallel', r, ks)
    if kind == '1line':
        x1 = byp[ks[0]]
        assert (x1['a'] * s0[1] - x1['b'] * s0[0]) % r == 0, ('s0 not the deleted slope', r)

# --- weights
total = F(0); ws = []
for x in surv:
    p, e, a, b, fd = x['p'], x['e'], x['a'], x['b'], x['fd']
    w = F(1, e)
    def aligned(mu, r, bb):   # mass of the hit line after the CRT translation puts it through 0
        return r ** bb * sum(wt for (k, l), wt in mu.items() if (a * k + b * l) % r ** bb == 0)
    if 2 in fd: w *= aligned(mu2, 2, min(fd[2], 4)) if p in (5, 17) else I(2, 16, mu2, min(fd[2], 4), a, b)
    if 3 in fd: w *= aligned(mu3, 3, min(fd[3], 2)) if p in (7, 19) else I(3, 9, mu3, min(fd[3], 2), a, b)
    for r in fd:
        if r < 5 or r not in strat: continue
        kind, ks, s0 = strat[r]
        if p in ks: w = F(0); break
        if kind == '2line': w *= F(r, r - 1)
        elif kind == '1line':
            d0 = byp[ks[0]]
            if (a * d0['b'] - b * d0['a']) % r == 0: w *= F(r, r - 1)
    ws.append((w, p)); total += w
print('bound:', total, float(total), 'LT1' if total < 1 else 'GE1')
json.dump({'survivors': sorted(x['p'] for x in surv), 'rounds': [{str(k): v for k, v in rd.items()} for rd in rounds],
           'bound': str(total)}, open(args[0] + '.weights.json', 'w'))
