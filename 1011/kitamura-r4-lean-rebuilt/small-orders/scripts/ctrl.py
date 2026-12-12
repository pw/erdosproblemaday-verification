import itertools,sys
def g6(n,E):
    A=set(map(frozenset,E)); bits=[]
    for j in range(1,n):
        for i in range(j): bits.append(1 if frozenset((i,j)) in A else 0)
    while len(bits)%6: bits.append(0)
    s=chr(n+63)
    for k in range(0,len(bits),6):
        v=0
        for b in bits[k:k+6]: v=v*2+b
        s+=chr(v+63)
    return s
def cyc(n): return [(i,(i+1)%n) for i in range(n)]
def myc(n,E):  # Mycielskian
    F=list(E)
    for (a,b) in E: F+=[(a,n+b),(b,n+a)]
    F+=[(n+i,2*n) for i in range(n)]
    return 2*n+1,F
out=[]
N,G=myc(5,cyc(5)); out.append(("grotzsch",g6(N,G)))
out.append(("C5",g6(5,cyc(5)))); out.append(("C7",g6(7,cyc(7))))
out.append(("K33",g6(6,[(i,j) for i in range(3) for j in range(3,6)])))
pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
out.append(("petersen",g6(10,pet)))
out.append(("K4",g6(4,list(itertools.combinations(range(4),2)))))
N2,G2=myc(N,G); out.append(("myc_grotzsch_chi5",g6(N2,G2)))
for name,s in out: print(s, file=open(f"out/ctrl_{name}.g6","w")); print(name,s)
