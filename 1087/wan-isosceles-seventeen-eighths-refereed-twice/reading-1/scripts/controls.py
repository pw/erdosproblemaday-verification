# Seat W1087: brute-force controls for the counting identities in Wan's #1087 manuscript.
import math, itertools, sys, random
from fractions import Fraction
from collections import defaultdict

TOL = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-9
def key(x): return round(x / TOL)

def d2(p, q): return (p[0]-q[0])**2 + (p[1]-q[1])**2

def I_apex(P):
    tot = 0
    for a in P:
        c = defaultdict(int)
        for p in P:
            if p is not a: c[key(d2(a, p))] += 1
        tot += sum(k*(k-1)//2 for k in c.values())
    return tot

def line_key(p, q):
    # perpendicular bisector: a x + b y = c, normalised
    a = q[0]-p[0]; b = q[1]-p[1]; c = (d2(q,(0,0)) - d2(p,(0,0)))/2
    n = math.hypot(a, b); a, b, c = a/n, b/n, c/n
    if a < -TOL or (abs(a) <= TOL and b < 0): a, b, c = -a, -b, -c
    return (key(a), key(b), key(c))

def on_line(L, x):  # L given as floats
    a, b, c = L
    return abs(a*x[0] + b*x[1] - c) <= 1e3*TOL

def I_bisector(P, mutate=False):
    w = defaultdict(int); rep = {}
    for p, q in itertools.combinations(P, 2):
        k = line_key(p, q); w[k] += 1
        if k not in rep:
            a = q[0]-p[0]; b = q[1]-p[1]; c = (d2(q,(0,0)) - d2(p,(0,0)))/2
            n = math.hypot(a, b); rep[k] = (a/n, b/n, c/n)
    tot = 0
    for k, wl in w.items():
        kl = sum(1 for x in P if on_line(rep[k], x))
        tot += wl * (kl + (1 if mutate else 0))
    return tot

def degenerate4(P):
    cnt = 0; disj = 0
    for Q in itertools.combinations(range(len(P)), 4):
        ds = [key(d2(P[i], P[j])) for i, j in itertools.combinations(Q, 2)]
        if len(set(ds)) < 6: cnt += 1
    return cnt

def equal_disjoint_segment_pairs(P):
    c = defaultdict(int); n = len(P); tot = 0
    # unordered pairs of disjoint segments of equal length
    segs = defaultdict(list)
    for i, j in itertools.combinations(range(n), 2): segs[key(d2(P[i], P[j]))].append((i, j))
    for L in segs.values():
        for (a, b), (c_, d) in itertools.combinations(L, 2):
            if len({a, b, c_, d}) == 4: tot += 1
    return tot

def shells_and_arcs(P):
    """pinned circles: (center index, radius key) -> list of site indices; check arc lemmas."""
    n = len(P); circles = {}
    for ai, a in enumerate(P):
        c = defaultdict(list)
        for pi, p in enumerate(P):
            if pi != ai: c[key(d2(a, p))].append(pi)
        for r, L in c.items(): circles[(ai, r)] = L
    viol = {'gap>=pi_more_than_1': 0, 'r_e>k_l': 0, 'more_than_2_arcs_per_line_per_circle': 0, 'I_S>SF': 0}
    rcount = defaultdict(int); arcs = []
    for (ai, r), L in circles.items():
        k = len(L)
        if k < 2: continue
        a = P[ai]
        ang = sorted((math.atan2(P[i][1]-a[1], P[i][0]-a[0]) % (2*math.pi), i) for i in L)
        big = 0; circ_arcs = []
        for t in range(k):
            th1, i1 = ang[t]; th2, i2 = ang[(t+1) % k]
            gap = (th2 - th1) % (2*math.pi)
            if k == 1: gap = 2*math.pi
            if gap >= math.pi - 1e-12: big += 1
            else: circ_arcs.append((min(i1, i2), max(i1, i2)))
        if k >= 3 and big > 1: viol['gap>=pi_more_than_1'] += 1
        per_line = defaultdict(int)
        for e in circ_arcs:
            rcount[e] += 1; per_line[line_key(P[e[0]], P[e[1]])] += 1; arcs.append(e)
        if any(v > 2 for v in per_line.values()): viol['more_than_2_arcs_per_line_per_circle'] += 1
    # r(e) <= k(l_e)
    for e, r in rcount.items():
        p, q = P[e[0]], P[e[1]]
        a = q[0]-p[0]; b = q[1]-p[1]; c = (d2(q,(0,0)) - d2(p,(0,0)))/2
        nrm = math.hypot(a, b); L = (a/nrm, b/nrm, c/nrm)
        kl = sum(1 for x in P if on_line(L, x))
        if r > kl: viol['r_e>k_l'] += 1
    # I_S <= S F_S for dyadic S, and sum F_S <= n(n-1)
    byS = defaultdict(lambda: [0, 0]); Ftot = 0
    for L in circles.values():
        k = len(L); S = 1 << (k.bit_length()-1)
        byS[S][0] += k*(k-1)//2; byS[S][1] += k; Ftot += k
    for S, (IS, F) in byS.items():
        if IS > S*F: viol['I_S>SF'] += 1
    return viol, Ftot, len(arcs)

def grid(k): return [(float(i), float(j)) for i in range(k) for j in range(k)]
def tri(k): return [(i + 0.5*j, j*math.sqrt(3)/2) for i in range(k) for j in range(k)]
def ngon(m, center=True, r=1.0, rot=0.0):
    P = [(r*math.cos(2*math.pi*t/m + rot), r*math.sin(2*math.pi*t/m + rot)) for t in range(m)]
    return P + ([(0.0, 0.0)] if center else [])
def rings(m, R): return [(0.0, 0.0)] + [p for r in range(1, R+1) for p in ngon(m, False, float(r))]
def line(n): return [(float(i), 0.0) for i in range(n)]
def rnd(n, seed=1):
    random.seed(seed); return [(random.random(), random.random()) for _ in range(n)]

configs = [('grid3', grid(3)), ('grid4', grid(4)), ('grid5', grid(5)), ('grid6', grid(6)), ('grid7', grid(7)),
           ('tri5', tri(5)), ('tri6', tri(6)), ('12gon+c', ngon(12)), ('20gon+c', ngon(20)), ('31gon+c', ngon(31)),
           ('rings8x4', rings(8, 4)), ('rings6x6', rings(6, 6)), ('line15', line(15)), ('random30', rnd(30)),
           ('square', grid(2)), ('pentagon', ngon(5, False))]
print(f"TOL={TOL}")
print(f"{'config':10s} {'n':>4s} {'I_apex':>8s} {'I_bis':>8s} {'I_mut':>8s} {'f4':>7s} {'n*I+eqdisj':>10s} {'(n-3)I<=12f':>11s} viol F arcs")
for name, P in configs:
    n = len(P); Ia = I_apex(P); Ib = I_bisector(P); Im = I_bisector(P, mutate=True)
    if n <= 49:
        f4 = degenerate4(P); ed = equal_disjoint_segment_pairs(P)
        ub = n*Ia + ed; conv = (n-3)*Ia <= 12*f4 if n >= 4 else None
        f4s, ubs = str(f4), str(ub)
        assert f4 <= ub, name
    else: f4s = ubs = '-'; conv = None
    viol, F, na = shells_and_arcs(P)
    print(f"{name:10s} {n:4d} {Ia:8d} {Ib:8d} {Im:8d} {f4s:>7s} {ubs:>10s} {str(conv):>11s} {sum(viol.values())} {F} {na}", "" if Ia == Ib else "  <-- IDENTITY FAILS")
# negative control for the gap lemma checker: two-site (diametric) circles exist in square -> big gaps = 2 per circle, allowed since k<3
