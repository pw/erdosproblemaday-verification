# Independent coverage check (seat HC): does each zone's finite spot list cover every integer pair m>=2, r>=3,
# in the sense of Lean's `Applies`? Uses only the dumped spot lists (Lean `group z a` for the 5 areas).
import json, sys, os
from fractions import Fraction as F
from math import ceil, floor
zones = sys.argv[1:]
areas = ['four','grid','x','y','corner']
for z in zones:
    spots = []
    for a in areas:
        spots += [tuple(map(lambda v: tuple(v) if isinstance(v, list) else v, s)) for s in json.load(open(f'dump/{a}-{z}.json'))['spots']]
    keys = set(spots); dup = len(spots) - len(keys)
    fixed = {(s[1], s[2]) for s in spots if s[0] == 'p'}
    miss_fixed = [(m, r) for m in range(2, 24) for r in range(3, 24) if (m, r) not in fixed]
    def iv(span):  # integer n with a*n <= b and d <= c*n, as (lo, hi) with hi None = infinity
        a, b, c, d = span
        if c == 0: return None if d > 0 else (0, None)
        lo = -(-d // c)
        hi = None if a == 0 else b // a
        return (lo, hi)
    def sweep(ints, points):
        n = 24; guard = 0
        while True:
            if n in points: n += 1; continue
            best = -1
            for lo, hi in ints:
                if lo <= n and (hi is None or hi >= n):
                    if hi is None: return None
                    best = max(best, hi)
            if best < 0: return n          # first uncovered integer
            n = best + 1; guard += 1
            if guard > 10**6: return 'loop'
    gaps = []
    for m in range(2, 24):
        ints = [iv(s[2]) for s in spots if s[0] == 'y' and s[1] == m]
        ints = [t for t in ints if t]
        g = sweep(ints, {r for (mm, r) in fixed if mm == m and r >= 24})
        if g is not None: gaps.append(('vertical m', m, g))
    for r in range(3, 24):
        ints = [iv(s[2]) for s in spots if s[0] == 'x' and s[1] == r]
        ints = [t for t in ints if t]
        g = sweep(ints, {m for (m, rr) in fixed if rr == r and m >= 24})
        if g is not None: gaps.append(('horizontal r', r, g))
    rects = []
    for s in spots:
        if s[0] == 'c':
            (a, b, c, d), (e, f, g_, h) = s[1], s[2]
            rects.append((F(a, b), F(c, d), F(e, f), F(g_, h)))
    X0 = min(r[0] for r in rects); X1 = max(r[1] for r in rects); Y0 = min(r[2] for r in rects); Y1 = max(r[3] for r in rects)
    area = sum((r[1] - r[0]) * (r[3] - r[2]) for r in rects)
    bad = sum(1 for r in rects if r[1] <= r[0] or r[3] <= r[2])
    overl = 0
    for i in range(len(rects)):
        for j in range(i):
            A, B = rects[i], rects[j]
            if min(A[1], B[1]) > max(A[0], B[0]) and min(A[3], B[3]) > max(A[2], B[2]): overl += 1
    tiles = (area == (X1 - X0) * (Y1 - Y0) and overl == 0 and bad == 0)
    ok = (dup == 0 and not miss_fixed and not gaps and tiles and X0 <= 0 and Y0 <= 0 and X1 >= F(1, 24) and Y1 >= F(1, 24))
    print(f"ZONE {z}: spots={len(spots)} dup={dup} missing_fixed={len(miss_fixed)} line_gaps={gaps} corner_rects={len(rects)} "
          f"bbox=x[{X0},{X1}] y[{Y0},{Y1}] area_sum==bbox:{area == (X1-X0)*(Y1-Y0)} overlaps={overl} degenerate={bad} COVERED={ok}", flush=True)
