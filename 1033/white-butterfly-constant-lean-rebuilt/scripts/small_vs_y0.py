# Erdős #1033: compare exact small values of h(n) with y0*n and y0*n + 2.
# h(3..7): our exhaustive search on 16 Dec (scripts/h1033.c, logs/h1033_small.log).
# h(8..10): our July 2026 computation (exhaustive; independent labelled cross-check only through n = 7).
from fractions import Fraction
y0 = Fraction(1463877226961, 10**12)   # lower end of the interval proved in Lean; y0 < this + 1e-12
h = {3: 6, 4: 8, 5: 9, 6: 10, 7: 12, 8: 13, 9: 14, 10: 16}
for n, v in h.items():
    lo, hi = y0 * n, (y0 + Fraction(1, 10**12)) * n
    print(f"n={n:2d} h={v:2d} y0*n={float(lo):.6f} h>=y0*n:{v >= hi} h<y0*n+2:{v < lo + 2} h-y0*n={float(v - lo):.6f}")
