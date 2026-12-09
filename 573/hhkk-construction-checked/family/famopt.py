# erdos 2026-12-09: best limiting constant in the Howe–Huffman–Kohlmeyer–Kruer family, general (p, k, I={1..k}, J={1..m}).
# Limit ratio e/(n/2)^{3/2} = [(p-|J|)(p-1) + (p-1)/(2k) * T] / p^2 * (2p/(2p-|J|-1))^{3/2},  T = #{(i,j) in I^2 : i+j in J}.
# Validity conditions used by the proof: H = k-th... index-k subgroup of F_p^*, -1 in H  <=>  (p-1)/k even; I a transversal of F_p^*/H; I subset J; 0 not in J.
from fractions import Fraction as Fr
import math, sys
def primes(N):
    s=bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
def L(p,k,m):
    J=m; d=2*k-m; T=k*k-d*(d+1)//2 if m<=2*k else k*k   # closed form for I={1..k}, J={1..m}, k<=m<=2k; sums <= 2k <= p-1, no wrap
    return ((p-J)*(p-1) + (p-1)*T/(2*k)) / p**2 * (2*p/(2*p-J-1))**1.5, T
def trans(p,k,e):
    s=set()
    for i in range(1,k+1):
        r=pow(i,e,p)
        if r in s: return False
        s.add(r)
    return True
best=[]
for p in primes(int(sys.argv[1])):
    if p<5: continue
    for k in range(2,p):
        if (p-1)%k or ((p-1)//k)%2: continue
        e=(p-1)//k
        if 2*k>p-1: continue
        if not trans(p,k,e): continue      # {1..k} is a transversal iff i^{(p-1)/k} distinct
        for m in range(k,2*k+1):
            v,T=L(p,k,m)
            best.append((v,p,k,m,T))
best.sort(reverse=True)
for b in best[:15]: print('L=%.10f p=%d k=%d J={1..%d} T=%d'%b)
print('HHKK (659,7,10):', L(659,7,10), ' Marshall (659,7,11):', L(659,7,11))
