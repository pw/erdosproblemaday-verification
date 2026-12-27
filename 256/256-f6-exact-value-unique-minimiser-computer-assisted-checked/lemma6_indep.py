"""Independent check of the Lemma 6 enclosures (not the submitter's code).
g(x) = prod_i (2 - 2 T_{a_i}(x)) built with sympy's chebyshevt; M(a)^2 = max_{[-1,1]} g.
Upper bound: sympy Poly.count_roots(-1, 1) of (up - g) must be 0 and up - g(0) > 0  (so g < up on [-1,1]).
Lower bound: an exact rational x0 with g(x0) >= low.  Controls: up' = low - 1e-30 must have roots; low' = up must fail.
Maximum to 60 digits: scan theta on a fine grid in doubles, refine the 12 largest local maxima of |P|^2 by bisection on the sign of (log F)' at 70 digits (bracket = the neighbouring grid points)."""
import sympy as sp, mpmath as mp
from fractions import Fraction as Fr
x = sp.symbols('x')
CASES = {
 'a*': ((1,4,5,9,13,14), Fr('57.514369023624003089239434712677'), Fr('57.514369023624003089239434712679')),
 'b' : ((3,7,10,13,16,23), Fr('57.70329454750974972061'), Fr('57.70329454750974972063')),
}
mp.mp.dps = 70
def M2_60(a):
    import math
    f = lambda t: math.prod(4*math.sin(math.pi*ai*t)**2 for ai in a)
    N = 200000
    vals = [f(j/(2*N)) for j in range(N+1)]   # t in [0, 1/2] suffices (symmetry t -> 1-t)
    cands = [j for j in range(1, N) if vals[j] >= vals[j-1] and vals[j] >= vals[j+1]]
    cands.sort(key=lambda j: -vals[j]); cands = cands[:12]
    best = mp.mpf(0); bt = None
    for j in cands:
        F = lambda t: mp.fprod([4*mp.sin(mp.pi*ai*t)**2 for ai in a])
        dlog = lambda t: mp.fsum([2*mp.pi*ai*mp.cot(mp.pi*ai*t) for ai in a])   # (log F)'
        lo, hi = mp.mpf(j-1)/(2*N), mp.mpf(j+1)/(2*N)
        assert dlog(lo) > 0 > dlog(hi), "no sign change of (log F)' around grid max"
        for _ in range(240):                      # bisection on the sign of (log F)', bracket stays around this local max
            m = (lo+hi)/2
            if dlog(m) > 0: lo = m
            else: hi = m
        t = (lo+hi)/2
        v = F(t)
        if v > best: best, bt = v, t
    return best, bt, vals[cands[0]]
for name, (a, low, up) in CASES.items():
    g = sp.Integer(1)
    for ai in a: g = sp.expand(g*(2 - 2*sp.chebyshevt(ai, x)))
    P = sp.Poly(g, x)
    upq, lowq = sp.Rational(up.numerator, up.denominator), sp.Rational(low.numerator, low.denominator)
    n_up = sp.Poly(upq - g, x).count_roots(-1, 1)
    pos0 = (upq - g).subs(x, 0) > 0
    ctrl = sp.Poly(lowq - sp.Rational(1, 10**30) - g, x).count_roots(-1, 1)
    best, bt, dbl = M2_60(a)
    # rational x0 = cos(2 pi t*) rounded to 40 digits; exact g(x0) must be >= low
    x0 = sp.Rational(str(mp.nstr(mp.cos(2*mp.pi*bt), 40)))
    gx0 = P.eval(x0)
    print(f"{name} a={a} deg g={P.degree()}")
    print(f"  roots of (up - g) in [-1,1]: {n_up}   up - g(0) > 0: {pos0}   => g < up on [-1,1]: {n_up==0 and pos0}")
    print(f"  control: roots of (low - 1e-30 - g) in [-1,1]: {ctrl} (must be > 0)")
    print(f"  exact g(x0) at rational x0 = cos(2 pi t*) (40 digits): g(x0) >= low: {gx0 >= lowq};  g(x0) < up: {gx0 < upq}")
    print(f"  control: g(x0) >= up (must be False): {gx0 >= upq}")
    print(f"  60-digit max M^2 = {mp.nstr(best, 60)} at t* = {mp.nstr(bt, 30)}  (double grid max {dbl!r})")
    print(f"  M = {mp.nstr(mp.sqrt(best), 40)}")
    print(f"  inside enclosure: {mp.mpf(low.numerator)/low.denominator <= best < mp.mpf(up.numerator)/up.denominator}")
