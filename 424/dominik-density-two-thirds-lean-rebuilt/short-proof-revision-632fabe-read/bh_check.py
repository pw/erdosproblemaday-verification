# Independent check of Appendix B (Brun-Hooley with coefficient bound), 632fabe.
# Part A: constants in exact arithmetic. Part B: build Hooley's system on small prime sets
# exactly as Lemma B.2/B.3/B.4 describe and test (S1)-(S4) exhaustively, with negative controls.
from fractions import Fraction as Fr
from math import factorial, exp, log, isqrt
import sys, itertools

def eps(l): return Fr(4)*Fr(3,4)**(2*l+3)/factorial(2*l+3)
print("== Part A: constants")
print("eps_0 =", eps(0), " == 9/32:", eps(0)==Fr(9,32))
print("eps_l <= 9/32*2^-l for l<60:", all(eps(l) <= Fr(9,32)/2**l for l in range(60)))
print("ratio eps_{l+1}/eps_l < 1/2 for l<60:", all(eps(l+1)/eps(l) < Fr(1,2) for l in range(60)))
print("loss recursion 9/16*2^-(l+1) + 9/32*2^-l == 9/16*2^-l:", all(Fr(9,16)/2**(l+1)+Fr(9,32)/2**l==Fr(9,16)/2**l for l in range(60)))
for l in range(4):
    Qp_in, Qm_in = Fr(4*(l+1)+8,2), Fr(4*(l+1)+9,2)   # exponents of z for IH at sqrt z
    b=2*l+2
    print(f" l={l}: IH levels z^{Qp_in}, z^{Qm_in}; new + level z^{Qp_in+b} (claim {4*l+8}); new - level z^{max(Qm_in+b,Qp_in+b+1)} (claim {4*l+9})")
t=Fr(9,16)
print("c = 1-t =", 1-t, "; C_plus = 1/(1-t) =", 1/(1-t), "<=24:", 1/(1-t)<=24, "; coef const (1+t)/(1-t) =", (1+t)/(1-t), "<=24:", (1+t)/(1-t)<=24)
print("e^{3/4} =", exp(0.75), "<=3;  log2+1/20 =", log(2)+0.05, "< 3/4")
print("perturbed control: with eps_0 at b=0 (i.e. layer b=0) loss would be", Fr(4)*Fr(3,4)/1, "> 1 -> fails t+eps<=1")

def primes_in(lo, hi):  # primes p with lo < p <= hi
    return [p for p in range(2, int(hi)+1) if p > lo and all(p % q for q in range(2, isqrt(p)+1))]

def mu_b(b):
    return lambda D: (-1)**len(D) if len(D) <= b else 0

def build(K0, z, l, top_b_override=None):
    """Return (P, lam_plus, lam_minus) as dicts frozenset->Fraction, following Lemma B.5's recursion."""
    P = primes_in(K0, z)
    if not P:
        return [], {frozenset(): Fr(1)}, {frozenset(): Fr(1)}
    sz = z**0.5
    S, lpS, lmS = build(K0, sz, l+1)
    u = max(K0, sz)
    T = [p for p in P if p > u]
    assert set(S) | set(T) == set(P) and not set(S) & set(T)
    b = 2*l+2 if top_b_override is None else top_b_override
    yp, ym = mu_b(b), mu_b(b+1)
    lp, lm = {}, {}
    for kT in range(len(T)+1):
        for DT in itertools.combinations(T, kT):
            DT = frozenset(DT)
            for DS, vp in lpS.items():
                vm = lmS.get(DS, Fr(0))
                D = DS | DT
                lp[D] = vp*yp(DT)
                lm[D] = vm*yp(DT) - vp*(yp(DT)-ym(DT))
    for DS, vm in lmS.items():  # lm_S may have support where lp_S doesn't (it doesn't, but be safe)
        if DS not in lpS:
            for kT in range(len(T)+1):
                for DT in itertools.combinations(T, kT):
                    DT=frozenset(DT); lm[DS|DT] = vm*yp(DT)
    return P, lp, lm

def x(D):
    r = Fr(1)
    for p in D: r /= p
    return r
def prod(D):
    r = 1
    for p in D: r *= p
    return r

def check(K0, z, l=0, C12=12, C24=24, top_b_override=None, verbose=True):
    P, lp, lm = build(K0, z, l, top_b_override)
    n = len(P); idx = {p:i for i,p in enumerate(P)}
    N = 1 << n
    def mask(D): return sum(1 << idx[p] for p in D)
    A = [Fr(0)]*N; B = [Fr(0)]*N
    for D, v in lp.items(): A[mask(D)] += v
    for D, v in lm.items(): B[mask(D)] += v
    # S1: subset sums
    sA, sB = A[:], B[:]
    for i in range(n):
        for m in range(N):
            if m >> i & 1: sA[m] += sA[m ^ (1<<i)]; sB[m] += sB[m ^ (1<<i)]
    ok1 = all(sB[m] <= (1 if m==0 else 0) <= sA[m] for m in range(N))
    # S2
    ok2p = all(abs(v) <= 1 for v in lp.values())
    maxabs_m = max(abs(v) for v in lm.values())
    lev_p = max((prod(D) for D,v in lp.items() if v != 0), default=1)
    lev_m = max((prod(D) for D,v in lm.items() if v != 0), default=1)
    # sigma(lambda, E) = sum_{E subset D} lambda(D) x(D): superset sums
    def xm(m):
        r=Fr(1)
        for i in range(n):
            if m>>i&1: r/=P[i]
        return r
    xs = [xm(m) for m in range(N)]
    gA = [A[m]*xs[m] for m in range(N)]; gB = [B[m]*xs[m] for m in range(N)]
    for i in range(n):
        for m in range(N):
            if not (m >> i & 1): gA[m] += gA[m | (1<<i)]; gB[m] += gB[m | (1<<i)]
    V = Fr(1)
    for p in P: V *= (1 - Fr(1,p))
    sp, sm = gA[0], gB[0]
    t_needed = 1 - sm/sp
    tl = Fr(9,16)/2**l
    ok3 = (sm <= V <= sp) and ((1-tl)*sp <= sm)
    pc = lambda m: bin(m).count("1")
    ok4p = all(abs(gA[m]) <= sp * C12**pc(m) * xs[m] for m in range(N))
    ok4m = all(abs(gB[m]) <= (1+tl)*sp * C24**pc(m) * xs[m] for m in range(N))
    worst4m = max(abs(gB[m])/(sp*24**pc(m)*xs[m]) for m in range(N))
    fin = all(abs(gB[m]) <= 24*V*24**pc(m)*xs[m] for m in range(N))
    if verbose:
        print(f" K0={K0} z={z} l={l} |P|={n} top_b={top_b_override}: S1={ok1} |l+|<=1={ok2p} max|l-|={maxabs_m} "
              f"levels+={lev_p}<=z^{4*l+8}:{lev_p<=z**(4*l+8)} levels-={lev_m}<=z^{4*l+9}:{lev_m<=z**(4*l+9)} "
              f"S3={ok3} (actual loss {float(t_needed):.3g}) S4+={ok4p} S4-={ok4m} (worst ratio {float(worst4m):.3g}) final(24V24^w/e)={fin}")
    return ok1, ok2p, ok3, ok4p, ok4m, fin

print("== Part B: exhaustive (S1)-(S4) on small prime sets (positive runs)")
for K0, z in [(3, 60), (4, 50), (2, 40), (6, 62), (12, 70)]:
    check(K0, z)
print("== Negative controls")
print(" (a) odd b at top layer (y+ = mu_3): S1 should fail")
check(3, 60, top_b_override=1)
print(" (b) coefficient constants 12->1 and 24->1: S4 should fail")
check(3, 60, C12=1, C24=1)
print(" (c) final bound with constant 24 replaced by 1/50:")
P, lp, lm = build(3,60,0)
