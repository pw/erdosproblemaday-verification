# Independent check of the etjxgp #757 set: (4,5) via FC's |B-B| >= 11 form, h(A) by branch-and-bound
# (not subset enumeration), and the progression certificate re-derived by code. Controls included.
import sys
from itertools import combinations
A = [0, 22, 39, 42, 44, 46, 53, 62, 78, 121, 134, 171, 181, 200, 208, 229, 235, 241]

def is45(S):
    for B in combinations(S, 4):
        if len({x - y for x in B for y in B}) < 11:   # B - B includes 0 and both signs
            return False
    return True

def max_sidon(S):
    S = sorted(S); best = [0, None]
    def rec(i, chosen, sums):
        if len(chosen) + (len(S) - i) <= best[0]: return
        if i == len(S):
            best[0] = len(chosen); best[1] = list(chosen); return
        x = S[i]; new = [x + y for y in chosen] + [2 * x]
        if len(set(new)) == len(new) and not (set(new) & sums):
            chosen.append(x); rec(i + 1, chosen, sums | set(new)); chosen.pop()
        rec(i + 1, chosen, sums)
    rec(0, [], frozenset()); return best

def aps(S):
    s = set(S); return [(a, b, 2*b - a) for a in S for b in S if a < b and 2*b - a in s]

# controls for the instruments
MT14 = None
assert not is45([0, 1, 2, 3]), "control: an AP-of-4 must fail (4,5)"
assert max_sidon([0, 1, 3, 7, 12, 20])[0] == 6, "control: a Sidon set must give its own size"
assert max_sidon([0, 1, 2])[0] == 2, "control: 0,1,2 has 0+2 = 1+1"
print("is45:", is45(A), "| diameter", max(A) - min(A), "| gcd of differences",
      __import__('math').gcd(*[x - A[0] for x in A[1:]]))
h, wit = max_sidon(A); print("h(A) =", h, "witness", wit)
E = [0, 22, 39, 42, 46, 134, 171, 181, 200, 235, 241]
print("their 11-set Sidon:", max_sidon(E)[0] == 11)
P = aps(A); print("3-APs in A:", len(P))
rows = {(0,22,44):(3,0),(0,39,78):(1,2),(22,42,62):(2,0),(22,78,134):(2,0),(39,46,53):(3,1),(42,44,46):(0,1),
        (42,121,200):(2,2),(44,53,62):(1,2),(46,62,78):(1,1),(121,181,241):(2,1),(134,171,208):(2,2),
        (171,200,229):(2,1),(181,208,235):(2,1),(229,235,241):(2,2)}
assert all(r in set(P) for r in rows), "a certificate row is not a 3-AP of A"
for col in (0, 1):
    tot = sum(w[col] for w in rows.values())
    per = {p: sum(w[col] for r, w in rows.items() if p in r) for p in A}
    print("col", "AB"[col], "total", tot, "per-point max", max(per.values()), "points at max", [p for p in A if per[p] == max(per.values())], "22 ->", per[22])
# brute-force re-derivation of the certificate's conclusion: every 6-set hitting all listed rows must contain 22 (col A),
# and no 6-set containing 22 hits all listed rows
hit = [c for c in combinations(A, 6) if all(set(r) & set(c) for r in rows)]
print("6-point hitting sets of the 14 rows:", len(hit))
# and of ALL 3-APs (a Sidon 12-subset's complement must hit every 3-AP)
hitall = [c for c in combinations(A, 6) if all(set(r) & set(c) for r in P)]
print("6-point hitting sets of all 3-APs:", len(hitall))
# negative control: drop one point -> 17-set; the certificate logic must not claim more than it should
B = A[:-1]; print("control 17-set h =", max_sidon(B)[0], "is45", is45(B))
