import itertools
from fractions import Fraction
# four labels: signs on pairs of 5 labels
pairs=[(i,j) for i in range(5) for j in range(i+1,5)]
def test4(e,S):  # S sorted 4 labels
    a,b,c,d=S
    E=lambda x,y: e[(x,y)] if x<y else -e[(y,x)]
    return abs(E(a,b)*E(c,d)-E(a,c)*E(b,d)+E(a,d)*E(b,c))==3
mx=0;pas=0;tot=0
for bits in itertools.product((1,-1),repeat=10):
    e=dict(zip(pairs,bits))
    c=sum(test4(e,S) for S in itertools.combinations(range(5),4))
    mx=max(mx,c)
    pas+=test4(e,(0,1,2,3));tot+=1
print('4-label: max passing in 5-set',mx,' P(pass)=',Fraction(pas,tot))
# triples: two-level construction on 4 labels (and show P)
tr=set()
for i in range(5):
    tr.add(frozenset(['inf',i,(i+1)%5])); tr.add(frozenset([i,(i+1)%5,(i+3)%5]))
pts=['inf',0,1,2,3,4]
print('design triples',len(tr))
ok=all(sum(frozenset(t) in tr for t in itertools.combinations(Q,3))==2 for Q in itertools.combinations(pts,4))
print('every 4 points span 2 triples',ok)
def acc(cols):  # three labels' colours -> passes level test
    return frozenset(cols) in tr and len(set(cols))==3
def pass3(c1,c2):  # c1,c2 colour pairs for 3 labels
    if len(set(c1))==1: return acc3(c2)
    return acc3(c1)
def acc3(c): return len(set(c))==3 and frozenset(c) in tr
# P(accept triple) = P(first colours form triple) + P(all equal first)*P(second forms triple)
import fractions
p1=Fraction(sum(acc3(c) for c in itertools.product(pts,repeat=3)),216)
pe=Fraction(6,216)
print('P(triple)',p1+pe*p1, 'target',Fraction(185,648))
# cap: 4 labels, two colour levels each; count passing triples <=2
mx=0
for c1 in itertools.product(pts,repeat=4):
    for c2 in itertools.product(pts,repeat=4):
        n=0
        for S in itertools.combinations(range(4),3):
            a=tuple(c1[i] for i in S)
            if len(set(a))==1: a=tuple(c2[i] for i in S)
            n+=acc3(a)
        mx=max(mx,n)
print('max passing triples among 4 labels',mx)
