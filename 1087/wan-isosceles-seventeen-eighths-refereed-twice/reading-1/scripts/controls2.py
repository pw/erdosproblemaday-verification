# negative controls for the arc-lemma checkers + lattice growth of I(n)
import math, sys
from collections import defaultdict
D = sys.argv[1]; sys.argv = [sys.argv[0], "1e-9"]; sys.path.insert(0, D); import controls as C
def r_e_mutated(P):
    # mutation: keep ALL consecutive arcs incl. gaps >= pi, and k=2 circles count both arcs
    circles = defaultdict(list)
    for ai, a in enumerate(P):
        for pi_, p in enumerate(P):
            if pi_ != ai: circles[(ai, C.key(C.d2(a, p)))].append(pi_)
    rc = defaultdict(int)
    for (ai, r), L in circles.items():
        a = P[ai]; ang = sorted((math.atan2(P[i][1]-a[1], P[i][0]-a[0]) % (2*math.pi), i) for i in L)
        k = len(ang)
        if k < 2: continue
        for t in range(k):
            e = tuple(sorted((ang[t][1], ang[(t+1) % k][1]))); rc[e] += 1
    bad = 0
    for e, r in rc.items():
        p, q = P[e[0]], P[e[1]]
        a = q[0]-p[0]; b = q[1]-p[1]; c = (C.d2(q,(0,0)) - C.d2(p,(0,0)))/2; n = math.hypot(a, b)
        kl = sum(1 for x in P if C.on_line((a/n, b/n, c/n), x))
        if r > kl: bad += 1
    return bad
print("NEG CONTROL r(e)<=k(l_e) with long arcs kept:", {nm: r_e_mutated(P) for nm, P in [('square', C.grid(2)), ('grid4', C.grid(4)), ('12gon+c', C.ngon(12))]})
print("lattice growth: k, n, I, I/(n^2 log n), log I/log n")
for k in [5, 8, 12, 16, 20, 25, 30]:
    P = C.grid(k); n = len(P); I = C.I_apex(P)
    print(k, n, I, round(I/(n*n*math.log(n)), 4), round(math.log(I)/math.log(n), 4))
