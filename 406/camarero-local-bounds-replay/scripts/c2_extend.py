# Seat C: own re-derivation of the 57 -> final-width step from the saved depth-57 start lists.
# For each saved start x (unit mod 3^57, offsets t with x*4^t mod 3^57 clean), DFS over all lifts digit by digit;
# report the deepest width at which some lift keeps >= c of the offsets (offsets restricted to t <= Bmax).
import sys
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
def deepest_from(x,offs,c,Lmax,d0=57):
    best=d0-1
    P=3**Lmax
    pw={t:pow(4,t,P) for t in offs}
    stack=[(d0,x,[t for t in offs if max((x*pw[t]%3**d0)//3**i%3 for i in range(d0))<=1])]
    while stack:
        k,xk,alive=stack.pop()
        if len(alive)<c: continue
        best=max(best,k)
        if k==Lmax: continue
        for j in (0,1,2):
            x2=xk+j*3**k
            al=[t for t in alive if (x2*pw[t]%3**(k+1))//3**k<=1]
            stack.append((k+1,x2,al))
    return best
cases=[('short',25000,4,64,'W=50002 (claim: 4 hits possible through width 62, none at 63)'),
       ('short',125000,4,86,'W=250002 (claim: through 84, none at 85)'),
       ('long',4782969,5,64,'W=9565940 c=5 (claim: through 62, none at 63)')]
for name,B,c,Lmax,label in cases:
    starts=[(int(r[2]),[int(t) for t in r[3].split(',') if int(t)<=B]) for r in rows if r[0]==name and r[1]=='57']
    starts=[s for s in starts if len(s[1])>=c]
    ds=[deepest_from(x,o,c,Lmax) for x,o in starts]
    print(f"{label}: {len(starts)} depth-57 starts with >= {c} offsets <= {B}; deepest width with >= {c} hits = {max(ds)}; #starts reaching it = {ds.count(max(ds))}")
    sys.stdout.flush()
# positive control: a start built from the verified ordinary witness (W=9565940, L=62, five hits) must reach 62
first=161843908573519797748185541826; offs2=[0,2708290,7089480,7416574,9028782]
x=pow(2,first,3**57); print("control: witness start reaches width", deepest_from(x,[o//2 for o in offs2],5,64))
