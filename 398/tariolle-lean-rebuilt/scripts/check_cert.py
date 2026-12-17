# Independent recheck of the Brocard finite certificate (seat A, 2026-12-17).
# Reads Base.lean + Part*.lean as DATA; recomputes n! mod p per prime incrementally (route differs from
# the Lean proof, which advances n! mod bigM, the product of all 32 primes).
import re, sys, os, glob
D = sys.argv[1]
base = open(os.path.join(D, 'Base.lean')).read()
bigM = int(re.search(r'def bigM : Nat := (\d+)', base).group(1))
mods = int(re.search(r'def mods : Nat := (\d+)', base).group(1))
primes = [(mods >> (20*i)) % (1 << 20) for i in range(32)]
def isprime(p):
    if p < 2: return False
    i = 2
    while i*i <= p:
        if p % i == 0: return False
        i += 1
    return True
prod = 1
for p in primes: prod *= p
print('32 primes min/max', min(primes), max(primes), 'distinct', len(set(primes)),
      'all prime', all(isprime(p) for p in primes), 'all 3 mod 4', all(p % 4 == 3 for p in primes),
      'bigM==product', prod == bigM)
# parse rows
row = re.compile(r'Cert\.chunk (\d+) (\d+) (\d+) (\d+) (0x[0-9a-fA-F]+|\d+) \(by decide \+kernel\)')
cert = {}
nrows = 0
for f in sorted(glob.glob(os.path.join(D, 'Part*.lean'))):
    for m in row.finditer(open(f).read()):
        n, k, x, y, w = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5), 0)
        nrows += 1
        for t in range(k):
            d = (w >> (25*t)) & ((1 << 25) - 1)
            if n+t in cert: print('DUPLICATE n', n+t)
            cert[n+t] = (primes[d & 31], (d >> 5) % (1 << 20))
print('rows', nrows, 'covered n', len(cert), 'min', min(cert), 'max', max(cert),
      'contiguous 8..999999', set(cert) == set(range(8, 1000000)))
def ok(fmodp, p, a):
    return (fmodp + 1 + a*a) % p == 0 and 0 < a < p
# per prime incremental factorial
byp = {}
for n, (p, a) in cert.items(): byp.setdefault(p, []).append((n, a))
bad = 0; used = {}
for p, lst in byp.items():
    need = dict(lst); f = 1; top = max(need)
    for n in range(1, top+1):
        f = f * n % p
        if n in need:
            if not ok(f, p, need[n]): bad += 1; print('FAIL n', n, 'p', p, 'a', need[n])
    used[p] = len(lst)
print('failures', bad, 'primes used', len(used), 'max n per... uses per prime min/max', min(used.values()), max(used.values()))
# controls
n0 = 999999; p0, a0 = cert[n0]
f = 1
for n in range(1, n0+1): f = f * n % p0
print('positive control n=999999', (p0, a0), ok(f, p0, a0), '| negative control a+1:', ok(f, p0, a0+1), '| a=0:', ok(f, p0, 0))
# planted: choose prime 1000003 (3 mod 4) and n=10, solve a by brute force
import math
pp = 1000003; fm = math.factorial(10) % pp
sols = [a for a in range(1, pp) if (fm + 1 + a*a) % pp == 0]
print('planted n=10 p=1000003 sols', sols[:2], 'accept', ok(fm, pp, sols[0]) if sols else None)
