# Independent combinatorial check of the F_e(3,3;4) <= 754 claim (seat F, 2026-12-05).
# Built from the PAPER's description only (Sections 4-5), not from the submitter's code.
import sys, itertools, json, time
from fractions import Fraction as F
n = 763
def mod(x): return x % n
# --- S from the paper: S0 = {±2^i, ±11*2^i : 0<=i<36}, S = S0 ∪ {±109, ±218}
S0 = set()
for i in range(36):
    for base in (1, 11):
        v = base * pow(2, i, n) % n
        S0.add(v); S0.add(mod(-v))
S = S0 | {109, 218, mod(-109), mod(-218)}
assert pow(2, 36, n) == 1 and all(pow(2, k, n) != 1 for k in range(1, 36)), "order of 2"
print("|S0| =", len(S0), " |S| =", len(S))
certS = None
if len(sys.argv) > 1:
    for line in open(sys.argv[1]):
        if line.startswith("S "): certS = set(int(x) for x in line.split()[1:])
    print("S equals certificate S line:", certS == S, " |certS| =", len(certS))
# multiplier group U = <8, -1>
U = {1}
while True:
    new = {mod(u * g) for u in U for g in (8, n - 1)} | U
    if new == U: break
    U = new
print("|U| =", len(U), " S invariant under U:", all(mod(u * s) in S for u in U for s in S))
# --- explicit graph
adj = [set() for _ in range(n)]
for x in range(n):
    for s in S: adj[x].add(mod(x + s))
assert all(x not in adj[x] for x in range(n)) and all(y in adj[x] for x in range(n) for y in adj[x] if x in adj[y])
edges = [(a, b) for a in range(n) for b in adj[a] if a < b]
tris = [(a, b, c) for (a, b) in edges for c in adj[a] & adj[b] if c > b]
print("vertices", n, "edges", len(edges), "triangles", len(tris))

def find_k4(adjl, verts):
    vs = set(verts)
    for a in verts:
        for b in adjl[a]:
            if b <= a or b not in vs: continue
            com = sorted(c for c in (adjl[a] & adjl[b]) if c in vs)
            for i, c in enumerate(com):
                for d in com[i + 1:]:
                    if d in adjl[c]: return (a, b, c, d)
    return None
t0 = time.time()
print("K4 in G:", find_k4(adj, list(range(n))), "(%.1fs)" % (time.time() - t0))
# positive control: add one edge {x,w} where {u,v,w} triangle and x ~ u,v, x !~ w
u, v, w = tris[0]
x = next(c for c in adj[u] & adj[v] if c != w and c not in adj[w])
adj2 = [set(a) for a in adj]; adj2[x].add(w); adj2[w].add(x)
print("positive control (added edge %d-%d): K4 found =" % (x, w), find_k4(adj2, list(range(n))))
# --- weights from the paper's tables (Section 5)
gam = {1: "0.584339", 2: "0.289273", 4: "1.952672", 11: "-0.534964", 22: "-0.384571", 44: "-0.184034",
       109: "-10.183410", 218: "-10.489155"}
wtab = {(0,1,2):"1.279300",(0,1,39):"0.996381",(0,1,65):"1.676315",(0,1,94):"0.556479",(0,1,261):"0.818485",
        (0,1,278):"1.470951",(0,1,292):"0.954528",(0,1,362):"0.677332",(0,1,382):"1.540614",(0,2,4):"1.346505",
        (0,2,109):"0.210658",(0,2,130):"1.506408",(0,2,181):"1.079939",(0,2,188):"0.661299",(0,2,209):"1.502847",
        (0,2,243):"0.883985",(0,4,143):"1.679482",(0,4,218):"0.382151",(0,4,349):"1.520820",(0,4,362):"1.049913",
        (0,11,22):"0.343714",(0,11,218):"0.175968",(0,11,387):"0.163539",(0,22,44):"0.213150",(0,44,109):"0.354759",
        (0,109,218):"0.031776"}
lam = F("-12.8536468")
def ekey(a, b):
    return min(min(mod(uu * (b - a)), mod(uu * (a - b))) for uu in U)
def tkey(t):
    best = None
    for vv in t:
        for uu in U:
            k = tuple(sorted(mod(uu * (z - vv)) for z in t))
            if best is None or k < best: best = k
    return best
G = {}
for s, val in gam.items():
    k = ekey(0, s); assert k not in G, "edge reps collide"; G[k] = F(val)
W = {}
for t, val in wtab.items():
    assert all(mod(b - a) in S for a, b in itertools.combinations(t, 2)), ("not a triangle", t)
    k = tkey(t); assert k not in W, ("triangle reps collide", t); W[k] = F(val)
ekeys = {ekey(a, b) for a, b in edges}; tkeys = {tkey(t) for t in tris}
print("edge orbits:", len(ekeys), "all covered:", ekeys <= set(G), "; triangle orbits:", len(tkeys), "all covered:", tkeys <= set(W),
      "; no unused reps:", set(W) <= tkeys and set(G) <= ekeys)
eg = {e: G[ekey(*e)] for e in edges}
tw = {t: W[tkey(t)] for t in tris}
SG = sum(eg.values()); SW = sum(tw.values()); N = len(edges)
lhs, rhs = SG - N * lam, 2 * SW
print("full G: sum gamma =", SG, " sum w =", SW)
print("  SG - N*lam =", lhs, "=", float(lhs), " | paper 3628713085333/5000000:", lhs == F(3628713085333, 5000000))
print("  2*SW =", rhs, "=", float(rhs), " | paper 45875375763/62500:", rhs == F(45875375763, 62500), " ineq:", lhs < rhs, " ratio", float(lhs / rhs))
# --- deletion
D = {0, 2, 4, 243, 245, 281, 486, 522, 524}
E2 = [e for e in edges if e[0] not in D and e[1] not in D]
T2 = [t for t in tris if not (set(t) & D)]
SG2 = sum(eg[e] for e in E2); SW2 = sum(tw[t] for t in T2)
l2, r2 = SG2 - len(E2) * lam, 2 * SW2
print("G-D: |V| =", n - len(D), " |E'| =", len(E2), " |T'| =", len(T2))
print("  SG' =", SG2, "(paper 4446559/250000:", SG2 == F(4446559, 250000), ")  SW' =", SW2, "(paper 177259227967/500000:", SW2 == F(177259227967, 500000), ")")
print("  SG'-|E'|lam =", l2, "=", float(l2), "  2SW' =", r2, "=", float(r2), "  ineq:", l2 < r2, " slack =", float(r2 - l2),
      " slack/|E'| (lambda room) =", float((r2 - l2) / len(E2)))
print("  K4 in G-D:", find_k4(adj, [v for v in range(n) if v not in D]))
# degree / triangle-per-edge stats
from collections import Counter
deg2 = Counter(len([y for y in adj[x] if y not in D]) for x in range(n) if x not in D)
print("  degree distribution in G-D:", sorted(deg2.items()))
# negative control for the inequality: Cay(Z763,S0) with same weights restricted (109/218 classes removed), same lambda
E0 = [e for e in edges if mod(e[1]-e[0]) in S0]; T0 = [t for t in tris if all(mod(b-a) in S0 for a,b in itertools.combinations(t,2))]
l0 = sum(eg[e] for e in E0) - len(E0) * lam; r0 = 2 * sum(tw[t] for t in T0)
print("neg control Cay(Z763,S0) restricted weights, same lambda: |E|=%d |T|=%d lhs=%.2f rhs=%.2f pass=%s" % (len(E0), len(T0), float(l0), float(r0), l0 < r0))
json.dump({"S": sorted(S), "U": sorted(U)}, open("/home/exedev/MathDyad/subs-1205/F582/ours/graph.json", "w"))
