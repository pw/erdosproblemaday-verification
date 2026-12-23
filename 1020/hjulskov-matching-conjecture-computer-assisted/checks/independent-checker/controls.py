import sys, os, time, copy
sys.path.insert(0, '.')
import hc_check as H, hc_fast as F
F.install()
D = os.path.expanduser('~/MathDyad/subs-1222/S39/data')
def sc(T, sp, data, hook=None):
    if hook is None: (v, ok), why = H.score_entry(T, sp, data); return v, ok, why
    ds = T['ds']; g = H.sgrid(sp); fac = H.sfactors(sp)
    if len(data) != H.extent(sp, ds): return 0, False, 'size'
    free, mats = H.hints(sp, ds, data); free, mats = hook(free, mats)
    vals = H.coefficients(g, H.make(g, sp), T)
    rows = H.assemble(g, fac, ds, free, mats, T['cols'], vals)
    v, ok = H.final(g[0], fac + fac + g[1], T['den'], T['caps'], rows); return v, ok, 'hook'
def show(name, r, expect):
    v, ok, why = r; passes = ok and v < 0
    print(f"CONTROL {name}: passes={passes} ok={ok} why={why} val={'%.6e' % v if v else 0} expect={'PASS' if expect else 'REJECT'} {'GOOD' if passes == expect else '*** CONTROL DID NOT BITE ***'}", flush=True)
def bigfree(free, mats):
    i, j = max(((i, j) for i in range(6) for j in range(len(free[i]))), key=lambda t: abs(free[t[0]][t[1]][1]))
    return i, j
def flip_sign(free, mats):
    free = [list(r) for r in free]; i, j = bigfree(free, mats); k, x = free[i][j]; free[i][j] = (k, -x); return free, mats
def scale_free(f):
    def h(free, mats):
        free = [list(r) for r in free]; i, j = bigfree(free, mats); k, x = free[i][j]; free[i][j] = (k, x * f.numerator // f.denominator); return free, mats
    return h
def zero_gram(free, mats):   # drop the largest Gram block entirely
    mats = list(mats); b = max(range(len(mats)), key=lambda b: len(mats[b])); mats[b] = [[] for _ in mats[b]]; return free, mats
from fractions import Fraction as Fr
for tag, key in [(a.split(':')[0], a.split(':')[1]) for a in sys.argv[1:]]:
    T = H.load_table('dump/' + tag + '.json'); zone = tag.split('-')[1]
    sp = [s for s in T['spots'] if H.key(s) == key][0]; data = open(os.path.join(D, zone, key), 'rb').read()
    print(f"== {tag} {key} bytes={len(data)}", flush=True)
    show('c known-good entry', sc(T, sp, data), True)
    show('a1 one byte removed', sc(T, sp, data[:-1]), False)
    b = bytearray(data); b[0] = (b[0] + 1) % 256; show('a2 ratio byte (byte 0) +1', sc(T, sp, bytes(b)), False)
    # flip the sign bit of the largest free-weight hint in the raw bytes (byte i+7 of its 8-byte word)
    pos = H.positions(data[0], H.sgrid(sp)[0], H.sfactors(sp)); best = max(range(6*len(pos)), key=lambda k: abs(H.integer(data, k, pos[k % len(pos)][1], 112, pos[k % len(pos)][2])))
    b = bytearray(data); b[1 + 8*best + 7] ^= 0x80; show(f'a3 sign bit flipped in hint word {best}', sc(T, sp, bytes(b)), False)
    show('a4 largest free coefficient x 101/100', sc(T, sp, data, scale_free(Fr(101, 100))), False)
    show('a5 largest Gram block zeroed', sc(T, sp, data, zero_gram), False)
    if sp[0] == 'p':
        for dm, dr in [(0, 1), (0, -1), (1, 0)]:
            sp2 = ('p', sp[1] + dm, sp[2] + dr); show(f'b moved to pair {sp2[1:]}', sc(T, sp2, data), False)
    else:
        span = sp[2] if sp[0] in 'xy' else sp[1]
        a_, b_, c_, d_ = span; lo, hi = Fr(a_, b_), Fr(c_, d_); wdt = hi - lo
        for nm, (nlo, nhi) in [('hi endpoint +10% of width', (lo, hi + wdt/10)), ('box shifted by its width', (lo + wdt, hi + wdt)), ('lo endpoint -10% of width', (max(lo - wdt/10, Fr(0)), hi))]:
            ns = (nlo.numerator, nlo.denominator, nhi.numerator, nhi.denominator)
            sp2 = (sp[0], sp[1], ns) if sp[0] in 'xy' else ('c', ns, sp[2])
            show(f'b {"x-" if sp[0]=="c" else ""}span {nm}', sc(T, sp2, data), False)
