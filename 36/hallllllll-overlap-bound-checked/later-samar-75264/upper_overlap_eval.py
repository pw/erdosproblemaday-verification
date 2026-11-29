import sys; sys.path.append("/home/exedev/.local/lib/python3.12/site-packages")
"""Run the referee seat's overlap_eval.py (27 Nov bundle) on Samar's N=37,632 function.
Only change: overlap_eval.exact_T asserts N < 2^14 as an int64 headroom guard. With 20-bit limbs each
convolution sum is < N * 2^40; for N = 37,632 < 2^15.2 that is < 2^55.2, well inside int64 (2^63).
We load the module source, relax that one guard to N < 2^22 (the true int64 limit for 20-bit limbs),
and leave everything else unchanged. Also: off-grid exact integration spot checks + float FFT route."""
import sys, json, re, time, random
from fractions import Fraction as F
BUNDLE = '/home/exedev/ErdosProblemADay-1128/verification/36/hallllllll-overlap-bound-checked/scripts'
src = open(BUNDLE + '/overlap_eval.py').read()
old = 'assert N < (1 << 14), "int64 headroom assumes N < 2^14"'
assert src.count(old) == 1
src = src.replace(old, 'assert N < (1 << 22), "int64 headroom: N*2^40 < 2^62"')
ns = {}
exec(compile(src, 'overlap_eval_relaxed', 'exec'), ns)
d = json.load(open(sys.argv[1])); a = d['numerators']; D = d['denominator']; N = len(a)
print('side conditions:', ns['side_conditions'](a, D) or 'all pass')
t = time.time()
T, mx, argmax, scale = ns['scores'](a, D)
print('limb-split convolution %.1fs' % (time.time() - t))
U = mx * scale
claim = F(477745309083403621075297261602751, 1254400000000000000000000000000000)
print('U =', U, '== claimed:', U == claim, 'argmax k:', argmax, 'num vertices', len(T))
vals = sorted(T.values(), reverse=True)
print('second best gap (exact):', (mx - vals[1]) * scale, float((mx - vals[1]) * scale))
print('count of vertices within 1e-15 of max:', sum(1 for v in vals if (mx - v) * scale < F(1, 10**15)))
for k in argmax + [0, 1, -1, N - 1, -(N - 1)]:
    assert ns['T_direct'](a, D, k) == T[k], k
print('definition-level sums agree at argmax and 4 other lags')
assert sum(T.values()) == sum(a) * (N * D - sum(a)); print('sum identity OK')
# off-grid exact integration (independent of tent formula) at 4 shifts near the peak
w = F(2, N); k0 = argmax[0]
rng = random.Random(1128)
for s in [k0 * w, k0 * w + F(1, 10**12), (k0 + F(1, 3)) * w, (k0 - F(1, 2)) * w]:
    hd = ns['H_direct_exact'](a, D, s)
    q = s / w; k = q.numerator // q.denominator; u = q - k
    hi = ((1 - u) * T.get(k, 0) + u * T.get(k + 1, 0)) * scale
    print('  s=%.15f direct==interp %s  <= U %s' % (float(s), hd == hi, hd <= U))
import numpy as np
Hf = ns['H_fft_float'](a, D)
ex = np.array([float(T[k] * scale) for k in range(-N, N + 1)])
print('float FFT vs exact max abs diff %.3e ; FFT argmax k %d' % (np.abs(Hf - ex).max(), int(np.argmax(Hf)) - N))
