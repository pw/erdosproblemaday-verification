# Independent check of a!b! | n! by two routes:
#  (1) Legendre valuations for EVERY prime p <= n (own sieve)
#  (2) exact big-integer route: a!b! | n!  <=>  (n+1)...(n+r) | C(n+r, a), r=a+b-n (requires r>=0)
import math, sys, time
def sieve(N):
    s = bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
def leg(p,m):
    t=0
    while m: m//=p; t+=m
    return t
PR = sieve(530000)
def route1(a,b,n):
    worst=None
    for p in PR:
        if p>n: break
        sl = leg(p,n)-leg(p,a)-leg(p,b)
        if worst is None or sl<worst[0]: worst=(sl,p)
        if sl<0: return False,(sl,p)
    # primes > n: a,b <= n needed; if a>n or b>n then fails at a prime in (n, max(a,b)]
    if max(a,b)>n: return False,('arg>n',)
    return True,worst
def route2(a,b,n):
    r=a+b-n
    if r<0: return None
    prod=1
    for k in range(1,r+1): prod*=n+k
    return math.comb(n+r,a) % prod == 0
cases=[("Elkies",230111,294839,524928,True),
       ("Elkies swapped",294839,230111,524928,True),
       ("a+1 (excess 23)",230112,294839,524928,False),
       ("b+1 (excess 23)",230111,294840,524928,False),
       ("n-1 same pair",230111,294839,524927,False),
       ("shift a-1,b+1",230110,294840,524928,None),
       ("7!6!|10!",7,6,10,True),("8!4! not | 10!",8,4,10,False),("5!5!|10!",5,5,10,True)]
for name,a,b,n,exp in cases:
    t=time.time(); r1=route1(a,b,n); r2=route2(a,b,n)
    print(f"{name:20s} a={a} b={b} n={n} excess={a+b-n} legendre={r1[0]} (min slack,prime)={r1[1]} bigint={r2} expected={exp} [{time.time()-t:.1f}s]")
