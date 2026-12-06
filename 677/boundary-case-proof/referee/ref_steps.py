import math
from math import comb, gcd
def lcm_upto(N):
    L = 1
    for i in range(1, N+1): L = L*i//gcd(L, i)
    return L
# (a) Step-2 conclusion checked DIRECTLY (not via binomial): if all n+1..n+2k divide lcm(1..2k-1) then n<4k. k<=40, n<=20000
viol = []
for k in range(2, 41):
    Lam = lcm_upto(2*k-1)
    for n in range(0, 20001):
        if all(Lam % (n+i) == 0 for i in range(1, 2*k+1)):
            if n >= 4*k: viol.append((n, k))
print("(a) n>=4k with all 2k terms | Lambda (k<=40,n<=20000):", viol)
# (a') binomial is increasing in n, so C(6k,2k) > Lambda suffices for all n>=4k
print("(a') C(6k,2k) > lcm(1..2k-1) for 2<=k<=3000:", all(comb(6*k, 2*k) > lcm_upto(2*k-1) for k in range(2, 3001, 1)) if False else None)
L = 1; ok = True; i = 0
lcms = [1]
for N in range(1, 6001):
    L = L*N//gcd(L, N); lcms.append(L)
print("(a') C(6k,2k) > lcm(1..2k-1), 2<=k<=3000:", all(comb(6*k, 2*k) > lcms[2*k-1] for k in range(2, 3001)))
print("(c) lcm(1..N) < 3^N, 1<=N<=6000:", all(lcms[N] < 3**N for N in range(1, 6001)))
print("(c) ln9 - 2*1.03883 =", math.log(9) - 2*1.03883, "; worst k of 1.03883(2k-1) - k ln9 over k>=1 is at k=1:", 1.03883 - math.log(9))
# (b) Step 3 direct: prime in (x, x+k] for k<=x<5k ; record failures
M = 200000
sieve = bytearray([1])*(M+1); sieve[0]=sieve[1]=0
for i in range(2, int(M**0.5)+1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
nxt = [0]*(M+2); q = None
for v in range(M, -1, -1):
    if sieve[v]: q = v
    nxt[v] = q
fails = []
for k in range(2, 30001):
    for x in range(k, 5*k):
        if nxt[x+1] > x+k: fails.append((x, k))
print("(b) x in [k,5k) with no prime in (x,x+k], k<=30000:", fails, " max x:", max(f[0] for f in fails))
# Nagura strict interval x<p<6x/5 for integer x in [25, 150000]; also smallest x where it fails below 25
bad = [x for x in range(25, 150001) if not (5*nxt[x+1] < 6*x)]
print("Nagura strict x<p<6x/5 fails for x in [25,150000]:", bad[:5])
print("Nagura strict fails below 25:", [x for x in range(2, 25) if not (5*nxt[x+1] < 6*x)])
