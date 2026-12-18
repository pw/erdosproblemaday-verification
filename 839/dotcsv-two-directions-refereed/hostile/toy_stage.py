#!/usr/bin/env python3
"""End-to-end toy of ONE stage of 7beev2 (Erdos #839), Sections 3-6, then a brute-force check
that the resulting finite sequence is admissible (no term = sum of >=2 consecutive earlier terms).

Parameters are far below the paper's 'large X' regime (p=3, d=8, P=6561, X=2^16, K=2 layers), so
the counting estimates are not being tested -- the LOGIC is: Section 3 colouring (computed exactly as
written), Section 4 packets, Section 5 codes (8), Section 6 rules 1, 2 and the suffix exclusion.
Extra artificial forbidden sites are added to core 1 (allowed: Section 4 works for any B) so that
discarded P-blocks appear and rule 1 has real work.

Controls:  --nocodes   E_i == 0 (checker must find violations)
           --norule1 / --norule2 / --nosuffix   drop one exclusion (report what happens)
"""
import sys, random, argparse
from collections import defaultdict
ap = argparse.ArgumentParser()
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--extra', type=int, default=6, help='artificial forbidden sites in core 1')
ap.add_argument('--nocodes', action='store_true')
ap.add_argument('--norule1', action='store_true')
ap.add_argument('--norule2', action='store_true')
ap.add_argument('--nosuffix', action='store_true')
ap.add_argument('--Xexp', type=int, default=16)
args = ap.parse_args()
random.seed(args.seed)

p, d = 3, 8
P = p ** d
L = 1 + 2 * p ** (3 * d // 4)
Vv = p ** (d // 4 - 1)
M = (L + Vv - 1) // Vv
g = lambda n: p * n + 1
inv = lambda a, n: pow(a, -1, n)

# ---------------- Section 3 colouring for p=3,d=8: residue mod p^4, then full precision a=4
def sec2_full_colour(u, lam, a):  # m=1, q=p, D0=1, record v00
    pa = p ** a
    ivs = []
    dig = []
    for j in range(a + 1):
        for s in range(2):
            num = (p ** s * pow(lam, j, pa) * u) % pa
            ivs.append(8 * num // pa)
            if s == 0 and j < a:
                dig.append(p * num // pa)
    f = [dig[a - 1 - k] for k in range(a)]
    sq = [0] * (2 * a - 1)
    for i1 in range(a):
        for i2 in range(a):
            sq[i1 + i2] += f[i1] * f[i2]
    from fractions import Fraction
    m0 = sum(Fraction(e, k + 1) for k, e in enumerate(sq))
    m1 = sum(Fraction(e, k + 2) for k, e in enumerate(sq))
    return (tuple(ivs), m0, m1, dig[0])

def sec3_colour_table(l):
    h = 4
    assert h >= d // 2  # d=8: straight to full precision with a=d-h=4
    a = d - h
    table = {}
    for x in range(P):
        s0 = x % p ** h
        U = (x - s0) // p ** h
        c = (1 + p * (2 * s0 - l) * inv(2, p ** a)) % p ** a
        lam = (-l * p * inv(c, p ** a)) % p ** a
        table[x] = (s0, sec2_full_colour(U % p ** a, lam, a))
    ids = {}
    out = [0] * P
    for x in range(P):
        out[x] = ids.setdefault(table[x], len(ids))
    return out, len(ids)

col = {}
ncol = {}
for l in (1, L):
    col[l], ncol[l] = sec3_colour_table(l)
# exhaustive check of the Section 3 property (6) for this colouring
for l in (1, L):
    classes = defaultdict(list)
    for x in range(P): classes[col[l][x]].append(x)
    bad = 0; sols = 0
    i2 = inv(2, P)
    for cl in classes.values():
        S = set(cl)
        for x in cl:
            for y in cl:
                rhs = ((y - x) * (1 + p * (x + y - l) * i2)) % P
                if rhs % p: continue
                base = (rhs // p) * inv(l, P // p) % (P // p)
                for k in range(p):
                    t = (y + base + k * (P // p)) % P
                    if t in S:
                        sols += 1
                        if not (x == y == t): bad += 1
    print(f"Sec3 colouring l={l}: colours={ncol[l]} max_class={max(len(v) for v in classes.values())} mono (6)-solutions={sols} violations={bad}")

# labels
lab_id = {}
def label(l, centre):
    return lab_id.setdefault((l, col[l][centre % P]), len(lab_id))
NL = 2 * P  # upper bound on number of labels (fixed before selecting indices)
M0 = 2 * (NL + 1) ** 2
D = 32 * M0 ** 3
def rec_num(par, la, lb):  # la, lb in [0,NL) or None
    ea = NL if la is None else la
    eb = NL if lb is None else lb
    return par + 2 * (ea + (NL + 1) * eb)
e = lambda r: 2 * M0 * M0 * r + r * r

# ---------------- old prefix: greedy admissible, sum < X
X = 2 ** args.Xexp
old = []
tot = 0
cand = 1
while True:
    # is cand a consecutive sum (len>=2) of old?
    ps = [0]
    for v in old: ps.append(ps[-1] + v)
    sset = {}
    bad = False
    for i in range(len(old)):
        for j in range(i + 2, len(old) + 1):
            if ps[j] - ps[i] == cand: bad = True; break
            if ps[j] - ps[i] > cand: break
        if bad: break
    if not bad:
        if tot + cand >= X: break
        old.append(cand); tot += cand
    cand += 1
b = len(old)
print(f"old prefix: {b} terms, sum {tot} < X={X}")

# ---------------- Section 4
c_off = (L * (L - 1) // 2 + (L - 1) // p) % p ** (3 * d // 4)
rhs = (c_off - L * (L - 1) // 2 - (L - 1) // p) % (P // p)
a0 = (rhs // p ** (3 * d // 4)) * inv(2, Vv) % Vv
def section4(J0, J1, B):
    B = sorted(set(x for x in B if J0 <= x < J1)); Bset = set(B)
    origin = random.randrange(P)
    s = J0 + ((origin - J0) % P)
    packets = []
    while s + P <= J1:
        bs, be = s, s + P
        inside = [x for x in B if bs <= x < be]
        ok = not any(x - bs < L or be - 1 - x < L for x in inside)
        if ok:
            r = random.randrange(M); period = L + Vv - 1; base = a0 + r * Vv
            used = set()
            for x in inside:
                k = (x - base) // period; st = base + k * period
                if not (st <= x < st + L) or x == st + c_off: ok = False; break
                used.add(st)
        if ok:
            n = bs
            for st in sorted(used):
                while n < st: packets.append((n, 1, n)); n += 1
                packets.append((st, L, st + c_off)); n = st + L
            while n < be: packets.append((n, 1, n)); n += 1
        s += P
    for (st, ln, r) in packets:
        assert r not in Bset
    # entries: (index rep, length, centre)
    return [(r, ln, st + (ln - 1) // 2) for (st, ln, r) in packets]

# ---------------- Section 6, one stage, K=2 layers
K = 2
N = [X * 8 ** i for i in range(K)]
H = 2 * N[-1] // X
stage = []      # list of (index, length, centre)
pieces = []     # (start_pos, end_pos_exclusive) of each piece in stage
cores = []      # list of (start_pos, end_pos) for cores
oldps = [0]
for v in old: oldps.append(oldps[-1] + v)

def forbid_near(s, G, lo, hi, F):
    # forbid n in [lo,hi) with |D g(n) - s - D G| <= D/2
    target = s + D * G
    n = ((target - D) // (D * p))
    for nn in (n - 1, n, n + 1, n + 2):
        if lo <= nn < hi and abs(D * g(nn) - target) * 2 <= D:
            F.add(nn)

count = defaultdict(int)
for i in range(K):
    lo, hi = N[i], 2 * N[i]
    F = set()
    refs = [g(e_[0]) for e_ in stage]
    rps = [0]
    for v in refs: rps.append(rps[-1] + v)
    # rule 1
    if not args.norule1:
        for jc, (cs, ce) in enumerate(cores):
            R = N[i] // N[jc]
            for r in range(cs, ce):
                for r2 in range(r + 1, min(ce, r + 2 * R)):
                    if (stage[r2][2] - stage[r][2]) % P == 0 and stage[r2][1] == stage[r][1]:
                        G = rps[r2 + 1] - rps[r]
                        if (G - 1) % p == 0:
                            n = (G - 1) // p
                            if lo <= n < hi: F.add(n); count['rule1'] += 1
    # rule 2: old-suffix crossing
    if not args.norule2:
        for st in range(b):
            s = oldps[b] - oldps[st]
            for k in range(1, min(H, len(stage)) + 1):
                forbid_near(s, rps[k], lo, hi, F); count['rule2old'] += 1
        # crossing a boundary between pieces
        for (ps_, pe_) in pieces[1:]:
            bd = ps_
            for left in range(1, H + 1):
                if bd - left < 0: break
                for right in range(1, H + 1 - left):
                    if bd + right > len(stage): break
                    G = rps[bd + right] - rps[bd - left]
                    forbid_near(0, G, lo, hi, F); count['rule2bd'] += 1
    # initial entry
    cands = [n for n in range(lo, lo + N[i] // 4 + 1) if n not in F]
    n0 = random.choice(cands[:50])
    stage.append((n0, 1, n0)); pieces.append((len(stage) - 1, len(stage)))
    # suffix exclusion for the core
    Fc = set(F)
    refs = [g(e_[0]) for e_ in stage]
    rps = [0]
    for v in refs: rps.append(rps[-1] + v)
    if not args.nosuffix:
        last = len(stage)
        for k in range(last - 1, -1, -1):  # suffix starting at stage position k (ends with initial)
            if last - k > H: break
            if k == last - 1: continue  # initial alone: length 1, not a source
            forbid_near(0, rps[last] - rps[k], lo, hi, Fc); count['suffix'] += 1
        if len(stage) <= H:
            for st in range(b):
                forbid_near(oldps[b] - oldps[st], rps[last], lo, hi, Fc); count['suffix'] += 1
    J0, J1 = 3 * N[i] // 2, 2 * N[i]
    B = set(n for n in Fc if J0 <= n < J1)
    if i == 0:
        B |= set(random.sample(range(J0, J1), args.extra))
    core = section4(J0, J1, B)
    cs = len(stage); stage.extend(core); ce = len(stage)
    cores.append((cs, ce)); pieces.append((cs, ce))
    print(f"layer {i+1}: forbidden(before initial)={len(F)} core-forbidden={len(B)} core entries={len(core)} of {J1-J0}")
print("rule counts:", dict(count))

# ---------------- codes (8)
labs = [label(ln, cen) for (_, ln, cen) in stage]
nS = len(stage)
E = []
for k in range(nS + 1):
    la = labs[k - 1] if k >= 1 else None
    lb = labs[k] if k < nS else None
    E.append(e(rec_num(k % 2, la, lb)))
assert all(0 <= x < D // 8 for x in E)
terms = list(old)
for k in range(1, nS + 1):
    t = D * g(stage[k - 1][0]) + (0 if args.nocodes else E[k] - E[k - 1])
    terms.append(t)
assert all(terms[i] < terms[i + 1] for i in range(len(terms) - 1)), "not increasing"

# ---------------- brute-force admissibility
pos = {v: i for i, v in enumerate(terms)}
mx = terms[-1]
viol = []
checked = 0
for i in range(len(terms)):
    s = terms[i]
    for j in range(i + 1, len(terms)):
        s += terms[j]
        if s > mx: break
        checked += 1
        k = pos.get(s)
        if k is not None and k > j:
            viol.append((i, j, k))
recip = sum(1.0 / t for t in terms[b:]) * D * p
print(f"terms={len(terms)} blocks checked={checked} VIOLATIONS={len(viol)} first={viol[:5]} "
      f"(stage reciprocal sum x Dp = {recip:.3f})")
sys.exit(1 if viol else 0)
