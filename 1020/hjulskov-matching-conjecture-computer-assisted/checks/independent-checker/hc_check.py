# Independent re-implementation (seat HC, 23 Dec 2026) of Erdos1020.Dyad.verify, written from the Lean
# definitions in src/Erdos1020General/Dyad{Core,Ops,Chain,Gram,Sign,Make,Series,Spot,Binary,Roster}.lean.
# Exact Python integers only. The symbolic per-group tables (layout, compiled chains, ds, den, caps, spot list)
# are read from JSON dumped by Lean (Dump.lean); everything per entry is recomputed here.
import sys, json, os, math, time
sys.setrecursionlimit(100000)

BITS = 448; HALF = 1 << (BITS - 1); PREC = 192; UNIT = 1 << PREC

def ediv(a, b):           # Lean Int `/` (Euclidean); x/0 = 0
    if b == 0: return 0
    return a // b if b > 0 else -(a // (-b))

def nsub(a, b): return a - b if a > b else 0   # Nat subtraction

def degree(s, i): return i // s + i % s

# ---- digits (DyadCore) ----
def code(l): return sum(x << (BITS * i) for i, x in l)
def size(l): return sum(abs(x) for _, x in l)
def centre(l): return sum(x for i, x in l if i == 0)
def upperPart(z): return (z + HALF) >> BITS
def lowerPart(z): return z - (upperPart(z) << BITS)

def digits(z, i, n):
    out = []
    while n > 0:
        if z == 0: break
        y = upperPart(z); x = z - (y << BITS)
        if x != 0: out.append((i, x))
        z = y; i += 1; n -= 1
    return out

def highPart(z, n): return (z + (HALF << (BITS * (n - 1)))) >> (BITS * n) if n >= 1 else (z + (HALF >> BITS*1 if False else 0))

def highPartExact(z, n):
    # Lean: (z + (half <<< (bits*(n-1)))) >>> (bits*n), with Nat n-1 truncated
    return (z + (HALF << (BITS * nsub(n, 1)))) >> (BITS * n)

def chunks(z, i, n, k):
    if k == 0: return digits(z, i, n)
    if z == 0: return []
    if n <= 1: return [(i, z)]
    m = n // 2
    y = highPartExact(z, m)
    x = z - (y << (BITS * m))
    return chunks(x, i, m, k - 1) + chunks(y, i + m, n - m, k - 1)

# Packed = (z, bound); Ball = (z, bound, err, ok)
def pread(s, d, z): return chunks(z, 0, d * s + 1, 8)
def lit(n): v = n << PREC; return (v, abs(v), 0, True)
REJECT = (0, 0, 0, False)
def badd(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] and b[3])
def bneg(a): return (-a[0], a[1], a[2], a[3])
def bsub(a, b): return badd(a, bneg(b))
def btimes(a, c): return (a[0] * c, a[1] * abs(c), a[2] * abs(c), a[3])
def widen(a, n): return (a[0], a[1], a[2] + n, a[3])
def raw(i, x): return (x << (BITS * i), abs(x), 0, True)
def ceiling(a, b): return (a + b - 1) // b

def cut(g, l):
    s, order = g
    out = []; lost = 0
    for i, x in l:
        if degree(s, i) <= order:
            y = x >> PREC
            lost += abs(x - (y << PREC)); out.append((i, y))
        else:
            lost += abs(x)
    return out, lost

def product(g, a, b):
    pz = a[0] * b[0]; pb = a[1] * b[1]
    if a[3] and b[3] and pb < HALF:
        loss = a[2] * (b[1] + b[2]) + a[1] * b[2]
        t, lost = cut(g, pread(g[0], g[1] + g[1], pz))
        return (code(t), size(t), ceiling(loss + lost, UNIT), True)
    return REJECT

def fraction(n, d):
    if d == 0: return REJECT
    a = n << PREC; q = ediv(a, d)
    return (q, abs(q), 0 if a == q * d else 1, True)

def improve(g, a, n, q):
    for _ in range(n):
        y = product(g, a, q)
        diff = bsub(lit(2), (y[0], y[1], 0, True))
        z = product(g, q, diff)
        q = (z[0], z[1], 0, True)
    return q

def guess(g, a):
    z = ediv(UNIT * UNIT, lowerPart(a[0]))
    k = 0 if g[1] == 0 else (g[1].bit_length() - 1) + 1
    return improve(g, (a[0], a[1], 0, True), k, (z, abs(z), 0, True))[0]

def chosen(g, z):
    s, order = g
    return [t for t in chunks(z, 0, order * s + 1, 8) if degree(s, t[0]) <= order]

def candidate(g, z): l = chosen(g, z); return (code(l), size(l), 0, True)
def lower(g, a):
    d = pread(g[0], g[1], a[0]); return nsub(2 * abs(centre(d)), size(d) + a[2])
def norm(g, a): return size(pread(g[0], g[1], a[0])) + a[2]

def acceptInverse(g, a, z):
    c = candidate(g, z)
    defect = bsub(lit(1), product(g, a, c))
    low = lower(g, a)
    if a[3] and a[1] < HALF and defect[3] and defect[1] < HALF and low > 0:
        return (c[0], c[1], ceiling(norm(g, defect) * UNIT, low), True)
    return REJECT

def inverse(g, a): return acceptInverse(g, a, guess(g, a))
def div(g, a, b): return product(g, a, inverse(g, b))

# ---- Make / Series ----
ZERO = lit(0); ONE = lit(1)
def reci(n): return fraction(1, n)
def smaller(n, a, b): return fraction(math.comb(nsub(n, max(a, b)), min(a, b)), math.comb(n, min(a, b)))
def mden(g, y, d): return bsub(ONE, div(g, product(g, d, y), bsub(ONE, y)))
def weight(g, y, d): return div(g, d, mden(g, y, d))
def point(g, k, r): return weight(g, reci(r), smaller(nsub(k * r, 1), nsub(k, 1), r))
def join(g, x, y, u, v): return (x, y, u[0], u[1], v[0], v[1], div(g, u[2], bsub(ONE, product(g, x, y))))

def fixed(g, m, r):
    b = point(g, m + 1, r); B = point(g, m, r); y = reci(r)
    return join(g, reci(m), y, (b, B, product(g, bsub(B, b), bsub(lit(m), y))),
                (point(g, m + 1, nsub(r, 1)), point(g, m, nsub(r, 1)), ZERO))

def pack(g, x, y, d, D, p):
    l = mden(g, y, d); h = mden(g, y, D)
    return (div(g, d, l), div(g, D, h), div(g, product(g, product(g, bsub(ONE, product(g, x, y)), x), p), product(g, l, h)))

def mproduct(g, f, n):
    acc = ONE
    for i in range(n): acc = product(g, acc, f(i))
    return acc

def varying(g, x, r): return mproduct(g, lambda i: bsub(ONE, inverse(g, badd(lit(r), btimes(x, i)))), r)

def delta(g, x, r, n):
    q = ZERO
    for i in range(n):
        u = badd(lit(r), btimes(x, i))
        h = div(g, lit(i), product(g, bsub(u, ONE), bsub(u, btimes(x, r))))
        q = badd(q, product(g, badd(ONE, product(g, product(g, x, x), q)), h))
    return q

def horizontal(g, x, r):
    d = varying(g, x, r); q = delta(g, x, r, r)
    return pack(g, x, reci(r), d, product(g, d, badd(ONE, product(g, product(g, x, x), q))), product(g, d, q))

def other(g, y, k): return mproduct(g, lambda i: bsub(ONE, inverse(g, bsub(lit(k), btimes(y, i + 1)))), nsub(k, 1))

def vertical(g, y, m):
    b = weight(g, y, other(g, y, m + 1)); B = weight(g, y, other(g, y, m))
    return (b, B, product(g, bsub(B, b), bsub(lit(m), y)))

def prev(g, y): return div(g, y, bsub(ONE, y))
def lineX(g, x, r): return join(g, x, reci(r), horizontal(g, x, r), horizontal(g, x, nsub(r, 1)))
def lineY(g, y, m): return join(g, reci(m), y, vertical(g, y, m), vertical(g, prev(g, y), m))

def table(f, n):
    a = []
    for i in range(n):
        a.append(f(i, lambda j, a=a: a[j] if j < len(a) else ONE))
    return a

def retr(a): return lambda j: a[j] if j < len(a) else ONE
def total(f, n):
    acc = ZERO
    for i in range(n): acc = badd(acc, f(i))
    return acc

def s_powers(g, y): return lambda j, f: ONE if j == 0 else product(g, f(j - 1), y)
def s_geom(g, r): return lambda j, f: ZERO if j == 0 else product(g, badd(ONE, f(j - 1)), r)
def s_moment(g, yp):
    return lambda j, f: product(g, bsub(ONE, total(lambda a: btimes(product(g, yp(j - a), f(a)), math.comb(j + 1, a)), j)), reci(j + 1))
def coeff(g, f, gy, j):
    v = product(g, f(j + 1), gy(j + 1))
    return product(g, btimes(v, (-1) ** (j + 2)), reci(j + 1))
def horner(g, x, a, k, n):
    if n == 0: return ZERO
    return badd(a(k), product(g, x, horner(g, x, a, k + 1, n - 1)))
def nest(g, x, i, n):
    if n == 0: return ONE
    return badd(ONE, product(g, product(g, x, nest(g, x, i + 1, n - 1)), reci(i + 1)))
def sexp(g, a):
    if a[3] and a[1] < HALF and norm(g, a) <= 2 * UNIT: return widen(nest(g, a, 0, 60), 1)
    return REJECT
def logs(g, x, y, n):
    yp = retr(table(s_powers(g, y), n + 1))
    f = retr(table(s_moment(g, yp), n + 1))
    gx = retr(table(s_geom(g, inverse(g, bsub(ONE, x))), n + 1))
    gy = retr(table(s_geom(g, inverse(g, bsub(ONE, y))), n + 1))
    a = [coeff(g, f, gy, j) for j in range(n)]
    ra = retr(a)
    b = total(lambda i: product(g, yp(i), reci(i + 1)), n + 1)
    return (badd(bneg(b), product(g, x, horner(g, x, ra, 0, n))),
            horner(g, x, lambda j: product(g, ra(j), gx(j + 1)), 0, n))
def pair(g, x, y):
    l = logs(g, x, y, 36)
    d = sexp(g, widen(l[0], 2 ** 32))
    h = widen(l[1], 2 ** 38)
    z = product(g, product(g, x, x), h)
    q = widen(nest(g, z, 1, 23), 2 ** 12)
    D = product(g, d, badd(ONE, product(g, z, q)))
    return pack(g, x, y, d, D, product(g, product(g, d, h), q))
def corner(g, x, y): return join(g, x, y, pair(g, x, y), pair(g, x, prev(g, y)))

# ---- Spot ----
def axis(p, g, i):
    a, b, c, d = p
    if b == 0 or d == 0 or g[1] < degree(g[0], i): return REJECT
    u = a * d; v = c * b; den = 2 * b * d
    return badd(fraction(u + v, den), product(g, fraction(v - u, den), raw(i, UNIT)))

def sgrid(sp): return (1, 0) if sp[0] == 'p' else (15, 6) if sp[0] == 'c' else (1, 10)
def sfactors(sp): return 0 if sp[0] == 'p' else 4 if sp[0] == 'c' else 7
def make(g, sp):
    if sp[0] == 'p': return fixed(g, sp[1], sp[2])
    if sp[0] == 'x': return lineX(g, axis(sp[2], g, 1), sp[1])
    if sp[0] == 'y': return lineY(g, axis(sp[2], g, 1), sp[1])
    return corner(g, axis(sp[1], g, 15), axis(sp[2], g, 1))

def key(sp):
    s = lambda p: '-'.join(map(str, p))
    if sp[0] == 'p': return f"p-{sp[1]}-{sp[2]}"
    if sp[0] == 'x': return f"x-{sp[1]}-{s(sp[2])}"
    if sp[0] == 'y': return f"y-{sp[1]}-{s(sp[2])}"
    return f"c-{s(sp[1])}-{s(sp[2])}"

# ---- Chain / coefficients ----
def chain_run(c, step):
    v = [ONE]
    for (i, j) in c['nodes']:
        v.append(step(i, v[j] if j < len(v) else ONE))
    return [v[i] if i < len(v) else ONE for i in c['outputs']]

def linear(vs, l):
    acc = ZERO
    for (i, c) in reversed(l):
        acc = badd(btimes(vs[i] if i < len(vs) else ONE, c), acc)
    return acc

def coefficients(g, inp, T):
    rd = lambda i: inp[i] if i < 7 else inp[6]
    vs = chain_run(T['powers'], lambda i, a: product(g, rd(i), a))
    ps = [linear(vs, f) for f in T['numerators']['forms']]
    dvs = chain_run(T['denomPowers'], lambda i, a: product(g, rd(i), a))
    ds = [inverse(g, linear(dvs, f)) for f in T['denom']['forms']]
    fac = chain_run(T['divisors'], lambda i, a: product(g, ds[i] if i < len(ds) else ONE, a))
    return [product(g, p, q) for p, q in zip(ps, fac)]

# ---- Binary hints ----
def byte(a, i): return a[i] if i < len(a) else 0
def mantissa(a, i):
    return (byte(a, i) + 256 * (byte(a, i + 1) + 256 * (byte(a, i + 2) + 256 * (byte(a, i + 3) +
            256 * (byte(a, i + 4) + 256 * (byte(a, i + 5) + 256 * (byte(a, i + 6) % 16)))))))
def rounded(n, shift):
    if shift == 0: return n
    q = n >> shift; r = n - (q << shift); h = 1 << (shift - 1)
    return q + 1 if (h < r or (r == h and q % 2 == 1)) else q
def integer(a, k, x, b, scale):
    i = 1 + 8 * k
    m = byte(a, i + 7); e = byte(a, i + 6) // 16 + 16 * (m % 128)
    v = mantissa(a, i) + (0 if e == 0 else 2 ** 52)
    n = v * scale; p = max(e, 1) + b; q = 1075 + 4 * x
    ans = rounded(n, q - p) if p < q else n << (p - q)
    return ans if m < 128 else -ans
def positions(ratio, s, d):
    if s == 1: return [(i, i, ratio ** i) for i in range(d + 1)]
    return [((i - j) * s + j, i - j, ratio ** (i - j)) for i in range(d + 1) for j in range(i + 1)]
def hrow(a, pos, k, n, b):
    out = []
    for idx, (pk, px, psc) in enumerate(pos):
        v = integer(a, k + n * idx, px, b, psc)
        if v != 0: out.append((pk, v))
    return out
def extent(sp, ds):
    return 1 + 8 * len(positions(16, sgrid(sp)[0], sfactors(sp))) * (6 + sum(n * n for n in ds))
def hints(sp, ds, a):
    pos = positions(byte(a, 0), sgrid(sp)[0], sfactors(sp))
    free = [hrow(a, pos, i * len(pos), 1, 112) for i in range(6)]
    mats = []; k = 6 * len(pos)
    for n in ds:
        mats.append([hrow(a, pos, k + i, n * n, 56) for i in range(n * n)])
        k += n * n * len(pos)
    return free, mats

# ---- Gram weights / assemble / score ----
def pdigit(s, d, l): l2 = [t for t in l if degree(s, t[0]) <= d]; return (code(l2), size(l2))
def gram_weights(s, d, ds, free, mats):
    w = [pdigit(s, d, free[i]) if i < len(free) else (0, 0) for i in range(6)]
    for bi, n in enumerate(ds):
        ent = [pdigit(s, d, l) for l in mats[bi]] if bi < len(mats) else []
        rd = lambda i: ent[i] if i < len(ent) else (0, 0)
        for i in range(n):
            for j in range(i + 1):
                z = 0; bd = 0
                for k in range(n):
                    a = rd(i * n + k); b = rd(j * n + k)
                    z += a[0] * b[0]; bd += a[1] * b[1]
                if j < i: z *= 2; bd *= 2
                w.append((z, bd))
    return w

def weigh(s, d, p): return (p[0], p[1], size(pread(s, d, p[0])) if p[1] < HALF else p[1])  # (z, pbound, massbound)

def assemble(g, d, ds, free, mats, cols, vals):
    s = g[0]
    W = [weigh(s, d + d, p) for p in gram_weights(s, d, ds, free, mats)]
    rows = []
    for col in cols:
        acc = ZERO
        for (bid, brows) in reversed(col):
            mz = 0; mpb = 0; mb = 0
            for r in brows:
                if r < len(W): mz += W[r][0]; mpb += W[r][1]; mb += W[r][2]
            v = vals[bid] if bid < len(vals) else ZERO
            acc = badd((mz * v[0], mpb * v[1], mb * v[2], v[3]), acc)
        rows.append(acc)
    return rows

def top(s, d, z):
    l = pread(s, d, z); c = centre(l); return c + size(l) - abs(c)
def cost(s, d, cap, a): return (cap * (size(pread(s, d, a[0])) + a[2]), a[3] and a[1] < HALF)
def smain(s, d, den, cap, c, v):
    if top(s, d, v[0]) < 0:
        rz = c[0] * den + v[0]; rb = c[1] * den + v[1]
        return (top(s, d, rz) + den * (c[2] + cap * v[2]), c[3] and v[3] and v[1] < HALF and rb < HALF)
    hv = top(s, d, c[0]) + c[2]; hok = c[3] and c[1] < HALF
    cv = cost(s, d, cap, v)
    return (den * (hv + cv[0]), hok and cv[1])
def getcap(caps, j): return caps[j] if j < len(caps) else 0
def final(s, d, den, caps, rows):
    if len(rows) < 5: return (0, False)
    c, x, y, z, v = rows[:5]; rest = rows[5:]
    head = smain(s, d, den, getcap(caps, 4), c, v)
    oval = 0; ook = True
    for idx, b in list(enumerate([x, y, z], 1)) + list(enumerate(rest, 5)):
        cv = cost(s, d, getcap(caps, idx), b); oval += cv[0]; ook = ook and cv[1]
    return (head[0] + den * oval, head[1] and ook)

def score_entry(T, sp, data):
    ds = T['ds']; den = T['den']; caps = T['caps']
    if len(data) != extent(sp, ds): return (0, False), 'size'
    g = sgrid(sp); fac = sfactors(sp)
    if not (g[0] == 1 or fac + fac + g[1] < g[0]): return (0, False), 'room'
    free, mats = hints(sp, ds, data)
    inp = make(g, sp)
    vals = coefficients(g, inp, T)
    rows = assemble(g, fac, ds, free, mats, T['cols'], vals)
    return final(g[0], fac + fac + g[1], den, caps, rows), 'ok'

def load_table(path):
    T = json.load(open(path))
    T['cols'] = [[(b[0], b[1]) for b in col] for col in T['cols']]
    T['spots'] = [(s[0], s[1], tuple(s[2])) if s[0] in 'xy' else
                  (('c', tuple(s[1]), tuple(s[2])) if s[0] == 'c' else ('p', s[1], s[2])) for s in T['spots']]
    return T

if __name__ == '__main__':
    # usage: hc_check.py DUMPDIR DATADIR TAG [start step]
    dump, datadir, tag = sys.argv[1:4]
    start = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    step = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    T = load_table(os.path.join(dump, tag + '.json'))
    zone = tag.split('-')[1]
    keys = [key(sp) for sp in T['spots']]
    assert len(set(keys)) == len(keys)
    best = None; npass = 0; nfail = 0; t0 = time.time()
    for idx in range(start, len(T['spots']), step):
        sp = T['spots'][idx]; k = keys[idx]
        data = open(os.path.join(datadir, zone, k), 'rb').read()
        t1 = time.time()
        (val, ok), why = score_entry(T, sp, data)
        passes = ok and val < 0
        npass += passes; nfail += (not passes)
        print(f"ENTRY {tag} {k} {'PASS' if passes else 'FAIL'} val={val} ok={ok} why={why} {time.time()-t1:.1f}s", flush=True)
        if passes and (best is None or -val < best[0]): best = (-val, k)
    print(f"DONE {tag} start={start} step={step} pass={npass} fail={nfail} min={best[0] if best else None} key={best[1] if best else None} den={T['den']}*2^304 {time.time()-t0:.0f}s", flush=True)
