# B = {0,1,7} U {3*floor(g(k))+1 : k>=1}, g(k) = (pi/24)(k+c)^2, c = 5/2 + 1/(2 sqrt 2)   (SumFree.lean)
# usage: genB.py XMAX out.bin [cshift] [beta_den]   -- cshift/beta_den give negative-control variants
import sys, struct, mpmath
mpmath.mp.dps = 60
X = int(sys.argv[1]); out = sys.argv[2]
c = mpmath.mpf(5)/2 + 1/(2*mpmath.sqrt(2)) + (mpmath.mpf(sys.argv[3]) if len(sys.argv) > 3 else 0)
beta = mpmath.pi / (mpmath.mpf(sys.argv[4]) if len(sys.argv) > 4 else 24)
els = {0, 1, 7}; mind = mpmath.mpf(1); k = 1
while True:
    gk = beta * (k + c) ** 2
    fl = int(mpmath.floor(gk)); fr = gk - fl
    mind = min(mind, fr, 1 - fr)
    v = 3 * fl + 1
    if v > X: break
    els.add(v); k += 1
s = sorted(els)
open(out, 'wb').write(struct.pack('<%dQ' % len(s), *s))
print('elements', len(s), 'max', s[-1], 'k_last', k - 1, 'min distance of g(k) to an integer', mpmath.nstr(mind, 5))
