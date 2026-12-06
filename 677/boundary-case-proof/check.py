# #677 boundary case m = n+k: lcm(n+1..n+k) != lcm(n+k+1..n+2k). Finite range + the proof's intermediate claims.
from math import lcm, comb
from functools import reduce
def L(a,b): return reduce(lcm, range(a,b+1), 1)
def isprime(q):
    if q<2: return False
    i=2
    while i*i<=q:
        if q%i==0: return False
        i+=1
    return True
bad=[]
for k in range(2,40):
    for n in range(0,3000):
        if L(n+1,n+k)==L(n+k+1,n+2*k): bad.append((n,k))
print("direct equalities k<40, n<3000:", bad)
# finite range the proof leaves: n+k <= 24, k >= 2
print("finite range n+k<=24 equalities:", [(n,k) for k in range(2,25) for n in range(0,25-k) if L(n+1,n+k)==L(n+k+1,n+2*k)])
# step check: whenever binom(n+2k,2k) <= lcm(1..2k-1) we must have n < 4k (k up to 300)
viol=[(n,k) for k in range(2,300) for n in range(4*k, 4*k+50) if comb(n+2*k,2*k) <= L(1,2*k-1)]
print("binom<=lcm with n>=4k (should be empty):", viol[:5])
# lcm(1..N) < 3^N (Hanson) spot check
print("lcm(1..N)<3^N for N<=2000:", all(L(1,N) < 3**N for N in range(1,2001)))
# Nagura: prime in (x, 6x/5) for 25<=x<=10^5
print("Nagura x in [25,1e5]:", all(any(isprime(q) for q in range(x+1, (6*x+4)//5 + 1) if 5*q < 6*x) for x in range(25,100001)))
# negative control: the same equality test finds the known overlapping coincidence lcm(3,4,5)=lcm(4,5,6) (shift 1, not k)
print("control (shift 1, k=3, n=2):", L(3,5)==L(4,6))
