# Count (n,r) in the ranges that survive condition (1): for each prime p<=r, p^{v_p((n+1)...(n+r+1))} <= n+r+1
def leg(p,m):
    t=0
    while m: m//=p; t+=m
    return t
R=[(2,2,3),(3,4,6),(4,4,10),(5,10,19),(6,9,36),(8,119,120),(10,245,398),(12,1011,1318),(13,2034,2399),(14,2033,4365),(22,524265,524928)]
P=[2,3,5,7,11,13,17,19,23]
tot=0
for r,lo,hi in R:
    c=0
    for n in range(lo,hi+1):
        if all(p**(leg(p,n+r+1)-leg(p,n))<=n+r+1 for p in P if p<=r): c+=1
    tot+=c; print(r,c)
print("total",tot)
