# Sanity: for true solutions n=4,5,7 no (p,a) over the 32 primes may pass (exhaustive over a);
# planted positive for n=10 via a = t^((p+1)/4) when -(10!+1) is a QR.
import re, sys, math
base = open(sys.argv[1]).read()
mods = int(re.search(r'def mods : Nat := (\d+)', base).group(1))
primes = [(mods >> (20*i)) % (1 << 20) for i in range(32)]
def ok(fmodp, p, a): return (fmodp + 1 + a*a) % p == 0 and 0 < a < p
for n in (4, 5, 7):
    tot = 0
    for p in primes:
        f = math.factorial(n) % p
        target = (-(f + 1)) % p
        tot += sum(1 for a in range(1, p) if a*a % p == target and ok(f, p, a))
    print('n', n, 'passing (p,a) pairs, exhaustive over 32 primes x all a:', tot)
n = 10
for p in primes:
    f = math.factorial(n) % p; t = (-(f+1)) % p
    if pow(t, (p-1)//2, p) == 1:
        a = pow(t, (p+1)//4, p); print('planted n=10', (p, a), 'accept', ok(f, p, a), 'corrupt a+1 accept', ok(f, p, a+1)); break
