# B1011 own re-derivation of the threshold-lowering arithmetic (written from RWWY v2 + my own reading,
# not from the submitter's script).
import itertools
F=lambda x: x//4
def h(n,j): return (3*(n-j))//8          # floor(3/8 (n-j)) = max degree allowed when deleting from an (n-j)-vertex graph
def U(n,t): return (n-t)**2//4 + sum(h(n,j) for j in range(t))
def tmax(n,M):
    t=0
    while t+1<=n and U(n,t+1)>=M: t+=1
    return t
def term(n,k,b,c): return (3*(n-k-b+1))//8 + min(b,c)
def smax(n,r,s,c):  # max over nondecreasing b_1..b_r in [0,s] of sum term
    return sum(max(term(n,k,b,c) for b in range(s+1)) for k in range(1,r+1))
def smax_brute(n,r,s,c):
    best=-10**9
    for bs in itertools.combinations_with_replacement(range(s+1),r):
        best=max(best,sum(term(n,k+1,b,c) for k,b in enumerate(bs)))
    return best
# decoupling check (max over nondecreasing sequences == per-k max)
for n in (30,33,38,43):
    for r in range(0,8):
        for s in (4,5):
            for c in (3,4):
                assert smax(n,r,s,c)==smax_brute(n,r,s,c),(n,r,s,c)
def check(n,M):
    tm=tmax(n,M)
    if tm>15: return None
    # C5-blowup exclusion margin: 64*e(G*)_lower - 13 (n-t)^2 must be > 0
    c5=min(64*(M-sum(h(n,j) for j in range(t)))-13*(n-t)**2 for t in range(0,tm+1))
    worst={}
    for K,c,name in ((10,3,'case1'),(16,4,'case2')):
        m=10**9
        for t in range(4,tm+1):
            for s in range(4,t+1):
                r=t-s
                bound=(n-r-4)**2//4 + K + smax(n,r,s,c)
                m=min(m,M-1-bound)   # need >=0 (bound <= M-1)
        worst[name]=m
    return tm,c5,worst
res={}
for name,Mf in (('A f4 = floor((n-3)^2/4)+6',lambda n:(n-3)**2//4+6),('B uniq  e=floor((n-3)^2/4)+5',lambda n:(n-3)**2//4+5),('C Thm1.5 e>=floor((n-4)^2/4)+17',lambda n:(n-4)**2//4+17)):
    print('==',name)
    ok=[]
    for n in range(20,201):
        r=check(n,Mf(n))
        good = r is not None and r[1]>0 and min(r[2].values())>=0
        ok.append((n,good))
        if 26<=n<=45 or not good and n<120: print(n,'tmax=%s C5margin=%s case1=%s case2=%s'%(r[0],r[1],r[2]['case1'],r[2]['case2']) if r else 'tmax>15', 'OK' if good else 'FAIL')
    bad=[n for n,g in ok if not g]
    print('   failing n in [20,200]:',bad[-5:] if bad else None,' -> holds for all n >=',(max(bad)+1) if bad else 20,'(checked to 200)')
# section 4: d2>=4 branch needs floor((n-4)^2/4)+16 <= floor((n-3)^2/4)+5 (strict for uniqueness)
print('Sec4 <= from n=',min(n for n in range(5,100) if all((m-4)**2//4+16<=(m-3)**2//4+5 for m in range(n,300))),
      '  strict from n=',min(n for n in range(5,100) if all((m-4)**2//4+16<(m-3)**2//4+5 for m in range(n,300))))
# real-number margin for large n (Case 2, s=4, r=t-4<=11): r(2n-r-75)/16 >= 0 ?
print('RWWY (2.1) original: need n>= ', min(n for n in range(10,200) if all(s*(m/8+s/16-177/16)>=0 for s in range(1,16) for m in range(n,400))))
