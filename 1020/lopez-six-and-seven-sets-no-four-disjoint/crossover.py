# Exact arithmetic for the two constructions in #1020 with no four pairwise disjoint r-sets.
from math import comb
for r in (6, 7):
    K = comb(4*r - 1, r)                       # all r-sets inside 4r-1 points
    D = lambda n: comb(n, r) - comb(n - 3, r)  # all r-sets meeting a fixed triple
    first = next(n for n in range(4*r, 200) if D(n) > K)
    frankl = 7*r - 3                           # Frankl 2013, n >= (2s+1)r - s with s = 3
    print(f"r={r}: clique {K:,}; triple at 4r = {D(4*r):,}, at 4r+1 = {D(4*r+1):,}; "
          f"triple first wins at n = {first}; between n = 4r = {4*r} and Frankl's n = {frankl}: "
          f"{first}..{frankl-1}")
    assert all(D(n+1) > D(n) for n in range(4*r, 400))
