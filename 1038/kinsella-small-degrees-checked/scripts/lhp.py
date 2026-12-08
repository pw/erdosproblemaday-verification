# R8 independent high-precision |E(f)| = |{x : |f(x)| < 1}| for monic f with given real roots.
# Route: coefficients in mpmath (40 digits) -> polyroots of f-1 and f+1 -> real roots -> sort -> sum the
# stretches whose midpoint has |f|<1.  (Submitter used rational bisection on a grid; this is a different route.)
import sys, mpmath as mp
mp.mp.dps = 40
def coeffs(roots):
    c = [mp.mpf(1)]
    for r in roots:
        c = [a - r*b for a, b in zip(c + [mp.mpf(0)], [mp.mpf(0)] + c)]
    return c  # highest degree first
def L(roots):
    roots = [mp.mpf(r) for r in roots]
    c = coeffs(roots)
    f = lambda x: mp.fprod([x - r for r in roots])
    xs = []
    for lev in (1, -1):
        cc = list(c); cc[-1] -= lev
        for z in mp.polyroots(cc, maxsteps=400, extraprec=200):
            if abs(mp.im(z)) < mp.mpf(10)**(-25): xs.append(mp.re(z))
    xs.sort()
    tot = mp.mpf(0)
    for a, b in zip(xs[:-1], xs[1:]):
        if b - a > mp.mpf(10)**(-30) and abs(f((a+b)/2)) < 1: tot += b - a
    return tot, len(xs)
if __name__ == "__main__":
    # positive control n=2: (x-c)^2 - h, roots c +- sqrt h, h in [0,1] -> 2 sqrt(1+h)
    for h in ["0.25", "0.5", "0.9"]:
        h = mp.mpf(h); v, _ = L([0.3 + mp.sqrt(h), 0.3 - mp.sqrt(h)])
        print("ctl n=2 h=%s  L=%s  2sqrt(1+h)=%s  diff=%s" % (mp.nstr(h,3), mp.nstr(v,25), mp.nstr(2*mp.sqrt(1+h),25), mp.nstr(v-2*mp.sqrt(1+h),3)))
    # negative control: h=2 (roots outside [-1,1] span) must NOT equal 2sqrt(1+h); true value 2sqrt3 - 2
    h = mp.mpf(2); v, _ = L([mp.sqrt(h), -mp.sqrt(h)])
    print("neg ctl h=2: L=%s vs 2sqrt(1+h)=%s, vs 2sqrt3-2=%s" % (mp.nstr(v,20), mp.nstr(2*mp.sqrt(3),20), mp.nstr(2*mp.sqrt(3)-2,20)))
    print("triple root n=3 (x)^3:", mp.nstr(L([0,0,0])[0], 25))
    for n in range(3, 9):
        v, k = L([-1] + [1]*(n-1))
        print("n=%d corner (x+1)(x-1)^%d: L=%s  (%d crossings)" % (n, n-1, mp.nstr(v, 30), k))
    # mirror check n=5
    print("mirror n=5:", mp.nstr(L([1] + [-1]*4)[0], 30))
