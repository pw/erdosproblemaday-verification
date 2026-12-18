#!/usr/bin/env python3
"""Toy-scale checks of Sections 3-5 of 7beev2 (Erdos #839).

(A) Section 3 reduction: for x=s0+p^h U, y=s0+p^h V, t=s0+p^h W,
    (6) mod p^(h+a)  <=>  U-V = lam (W-V) mod p^a  with lam = -l p (1+p(2 s0-l)/2)^(-1),
    for a <= min(h, d-h).  Control: a = h+1 (must fail sometimes).
(B) Section 4 packets: c, residue class a0 mod V, M = 1+2p^(d/2+1); full deletion procedure on an
    interval J with a random forbidden set B; check (i) no forbidden index retained,
    (ii) every packet sum = representative's g * ... i.e. g(rep) = l g(center) = packet sum (mod P),
    (iii) every gap between consecutive packets sums to 0 mod P (=> span congruence for all blocks),
    (iv) retained >= |J| - 2P - C L|B|, report C.
(C) Section 5: span-sum formula (y-x+l)(1+p(x+y)/2) == sum of g over span (mod P) and its
    equivalence with (6).
"""
import random, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def inv(a, n): return pow(a, -1, n)

fails = 0
# ---------- (A)
for (p, d) in [(3, 8), (3, 12), (9, 8), (3, 16), (27, 8)]:
    P = p ** d
    for l in [1, 1 + 2 * p ** (3 * d // 4), 2, 5]:
        if l % 3 == 0: continue
        bad = ctrl_mismatch = 0
        h = 4
        while h <= d - 1:
            for a in range(1, h + 4):
                mod_hi, mod_a = p ** (h + a), p ** a
                for _ in range(400):
                    s0 = random.randrange(p ** h)
                    U, V = random.randrange(p ** (d - h)), random.randrange(p ** (d - h))
                    # pick W either random or solving (2) to get positives
                    c = (1 + p * (2 * s0 - l) * inv(2, mod_a)) % mod_a
                    lam = (-l * p * inv(c, mod_a)) % mod_a
                    if random.random() < 0.5:
                        # solve U-V = lam (W-V) mod p^a for W: lam = p*unit; need p | U-V
                        U = V + p * random.randrange(p ** (d - h))
                        unit = lam // p
                        W0 = (V + ((U - V) // p) * inv(unit, p ** (a - 1))) % (p ** (a - 1)) if a > 1 else V
                        W = W0 + p ** max(a - 1, 0) * random.randrange(p ** (d - h))
                    else:
                        W = random.randrange(p ** (d - h))
                    x, y, t = s0 + p ** h * U, s0 + p ** h * V, s0 + p ** h * W
                    i2 = inv(2, mod_hi)
                    six = (l * p * (t - y) - (y - x) * (1 + p * (x + y - l) * i2)) % mod_hi == 0
                    two = (U - V - lam * (W - V)) % mod_a == 0
                    if six != two:
                        if a <= min(h, d - h): bad += 1
                        elif a >= h + 2: ctrl_mismatch += 1
                        else: pass
            h += 1
        print(f"(A) p={p} d={d} l={l}: equivalence failures (a<=min(h,d-h)) = {bad}; control a>=h+2 mismatches = {ctrl_mismatch}")
        fails += bad

# ---------- (C) span sum
for (p, d) in [(3, 8), (9, 8)]:
    P = p ** d
    bad = 0
    for _ in range(2000):
        l = random.choice([1, 1 + 2 * p ** (3 * d // 4)])
        x = random.randrange(10 ** 7) + l
        y = x + random.randrange(1, 10 ** 6)
        s = sum(p * n + 1 for n in range(x - (l - 1) // 2, y + (l - 1) // 2 + 1)) if (y - x + l) < 3000 else None
        lhs = ((y - x + l) * (1 + p * (x + y) * inv(2, P))) % P
        # closed form exact: sum_{n=A}^{B} (pn+1) = p*(A+B)(B-A+1)/2 + (B-A+1)
        A_, B_ = x - (l - 1) // 2, y + (l - 1) // 2
        exact = (p * (A_ + B_) * (B_ - A_ + 1) // 2 + (B_ - A_ + 1)) % P
        if lhs != exact or (s is not None and s % P != exact): bad += 1
        # (6) <=> span = l g(t)
        t = random.randrange(10 ** 7)
        e6 = (l * p * (t - y) - (y - x) * (1 + p * (x + y - l) * inv(2, P))) % P == 0
        es = (exact - l * (1 + p * t)) % P == 0
        if e6 != es: bad += 1
    print(f"(C) p={p} d={d}: span-formula / (6)-equivalence failures = {bad}")
    fails += bad

# ---------- (B) Section 4 procedure
def section4(p, d, Jlen, nB, Jstart):
    P = p ** d
    L = 1 + 2 * p ** (3 * d // 4)
    Vv = p ** (d // 4 - 1)
    M = (L + Vv - 1) // Vv
    assert (L + Vv - 1) % Vv == 0 and M == 1 + 2 * p ** (d // 2 + 1)
    g = lambda n: p * n + 1
    Pp = P // p
    binom = L * (L - 1) // 2
    G = p ** (3 * d // 4)
    c = (binom + (L - 1) // p) % G
    assert 0 <= c < L
    # residue class of admissible starts mod Vv: (L-1) a == c - binom - (L-1)/p mod P/p
    rhs = (c - binom - (L - 1) // p) % Pp
    assert rhs % G == 0
    a0 = (rhs // G) * inv(2, Vv) % Vv if Vv > 1 else 0
    # check starts
    ok_class = all(((L * g(a + (L - 1) // 2) - g(a + c)) % P == 0) == (a % Vv == a0)
                   for a in random.sample(range(10 ** 6), 300))
    J0, J1 = Jstart, Jstart + Jlen
    B = sorted(random.sample(range(J0, J1), nB))
    Bset = set(B)
    origin = random.randrange(P)
    first = J0 + ((origin - J0) % P)
    blocks = []
    s = first
    while s + P <= J1:
        blocks.append(s); s += P
    packets = []  # (start, length, rep)
    discarded_blocks = 0
    for bs in blocks:
        be = bs + P
        inside = [b for b in B if bs <= b < be]
        if any(b - bs < L or be - 1 - b < L for b in inside):
            discarded_blocks += 1; continue
        r = random.randrange(M)
        period = L + Vv - 1
        base = a0 + r * Vv
        def long_start(site):  # start of the layout's long packet containing site, or None (gap)
            k = (site - base) // period
            st = base + k * period
            return st if st <= site < st + L else None
        bad_layout = False
        used = {}
        for b in inside:
            st = long_start(b)
            if st is None or b == st + c:
                bad_layout = True; break
            used[st] = True
        if bad_layout:
            discarded_blocks += 1; continue
        n = bs
        for st in sorted(used):
            assert bs <= st and st + L <= be
            while n < st:
                packets.append((n, 1, n)); n += 1
            packets.append((st, L, st + c)); n = st + L
        while n < be:
            packets.append((n, 1, n)); n += 1
    reps = [r for _, _, r in packets]
    bad_forbid = sum(1 for r in reps if r in Bset)
    bad_packet = sum(1 for (st, ln, r) in packets
                     if (p * (st * ln + ln * (ln - 1) // 2) + ln - g(r)) % P != 0)
    bad_gap = 0
    for (s1, l1, _), (s2, _, _) in zip(packets, packets[1:]):
        a_, b_ = s1 + l1, s2 - 1
        if b_ >= a_:
            gs = p * (a_ + b_) * (b_ - a_ + 1) // 2 + (b_ - a_ + 1)
            if gs % P: bad_gap += 1
    # centres for longs are congruent: rep = l*g(centre) mod P
    lost = Jlen - len(reps)
    Cconst = (lost - 2 * P) / (L * nB) if nB else 0
    return dict(P=P, L=L, V=Vv, M=M, c=c, a0=a0, class_ok=ok_class, blocks=len(blocks),
                discarded_blocks=discarded_blocks, reps=len(reps), forbidden_retained=bad_forbid,
                bad_packets=bad_packet, bad_gaps=bad_gap, lost=lost, C_est=round(Cconst, 2))

for (p, d, Jlen, nB) in [(3, 8, 60 * 3 ** 8, 20), (3, 8, 60 * 3 ** 8, 200), (3, 12, 8 * 3 ** 12, 8)]:
    for trial in range(2):
        res = section4(p, d, Jlen, nB, random.randrange(10 ** 6))
        print(f"(B) p={p} d={d} |J|={Jlen} |B|={nB}: {res}")
        fails += res['forbidden_retained'] + res['bad_packets'] + res['bad_gaps'] + (0 if res['class_ok'] else 1)
print("TOTAL FAILS", fails)
sys.exit(1 if fails else 0)
