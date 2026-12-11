# KX own post-processing + controls for #132 (reads only my enumerator output and his JSON as data)
import json, itertools, math, random, sys
import numpy as np
OUT='/home/exedev/MathDyad/subs-1211/KX/out/'; DL='/home/exedev/MathDyad/subs-1211/KX/dl132/'
def pairs(N): return [(i,j) for i in range(N) for j in range(i+1,N)]
def load(fn,N):
    P=pairs(N); res=[]
    for line in open(fn):
        s,b=line.split(); res.append(({P[t]:int(s[t]) for t in range(len(P))},int(b)))
    return res
def canon(c,N):
    best=None
    for r in range(N):
        for f in (1,-1):
            m=lambda v:(f*v+r)%N
            s=tuple(c[tuple(sorted((m(i),m(j))))] for (i,j) in pairs(N))
            if best is None or s<best: best=s
    return best
def prof(c,verts,D):
    cnt=[0]*D
    for (i,j),v in c.items():
        if i in verts and j in verts: cnt[v]+=1
    return cnt
def qviol(c,N):
    for i,j,k,l in itertools.combinations(range(N),4):
        a,b,cc,d,e,f=c[(i,j)],c[(j,k)],c[(k,l)],c[(i,l)],c[(i,k)],c[(j,l)]
        if (e<=a and f<=cc) or (e<=cc and f<=a) or (e<=b and f<=d) or (e<=d and f<=b): return True
    return False
def rankcol(pts,tol=1e-9):
    N=len(pts); P=pairs(N); ds=[math.dist(pts[i],pts[j]) for i,j in P]
    lv=sorted(ds); levels=[]
    for x in lv:
        if not levels or x-levels[-1]>tol: levels.append(x)
    return {P[t]:min(range(len(levels)),key=lambda k:abs(levels[k]-ds[t])) for t in range(len(P))}, levels
def reg(k,m=None):
    m=m if m is not None else k
    return [(math.cos(2*math.pi*i/k),math.sin(2*math.pi*i/k)) for i in range(m)]
print('== CONTROLS for the Q check')
random.seed(1); bad=0
for trial in range(4000):
    N=random.choice([6,7,8])
    ang=sorted(random.uniform(0,2*math.pi) for _ in range(N)); ax=random.uniform(0.2,1)
    pts=[(math.cos(a),ax*math.sin(a)) for a in ang]   # strictly convex (on an ellipse)
    c,_=rankcol(pts,1e-12)
    if qviol(c,N): bad+=1
print('positive control: random convex polygons on ellipses, rank colourings violating Q:',bad,'/ 4000 (must be 0)')
for name,pts in [('R6',reg(6)),('R7-',reg(7,6)),('R7',reg(7))]:
    c,lv=rankcol(pts); print('positive control',name,'#distances',len(lv),'Q violated?',qviol(c,len(pts)),'profile',prof(c,range(len(pts)),len(lv)))
c,_=rankcol(reg(6)); c2=dict(c); c2[(0,3)]=0; c2[(0,1)]=2
print('negative control: R6 colouring with main diagonal (0,3)->smallest, side (0,1)->largest: Q violated?',qviol(c2,6),'(must be True)')
c3={p:(0 if (p[1]-p[0]) in (2,3,4) else 2) for p in pairs(6)}
print('negative control: all diagonals smallest, sides largest: Q violated?',qviol(c3,6),'(must be True)')
print('== N=6, D=3')
H=load(OUT+'ord_6_3.txt',6); print('solutions',len(H),'B-flag fails',sum(1 for c,b in H if not b))
orb={}
for c,b in H: orb.setdefault(canon(c,6),[]).append((c,b))
print('dihedral orbits',len(orb))
R6=canon(rankcol(reg(6))[0],6); R7m=canon(rankcol(reg(7,6))[0],6)
print('R6 in output:',R6 in orb,' R7- in output:',R7m in orb)
surv=[]
for k,v in sorted(orb.items()):
    c=v[0][0]; p=prof(c,range(6),3); sp=sorted(p,reverse=True)
    ok= sp in ([6,6,3],[5,5,5]) and p[2]<=5
    tag=' R6' if k==R6 else (' R7-' if k==R7m else '')
    print(' orbit size',len(v),'profile(d1,d2,D)',p,'Fishburn&muD<=5',ok,'B',v[0][1],tag)
    if ok: surv.append(k)
print('survivors',len(surv))
# his three listed orbits
cert=json.load(open(DL+'k6_D3_hexagons_certificate.json'))
for o in cert['fishburn_and_muDelta_le_5_orbits']:
    c={}
    for i,v in enumerate(o['sides']): c[tuple(sorted((i,(i+1)%6)))]=v
    for i,v in enumerate(o['step2']): c[tuple(sorted((i,(i+2)%6)))]=v
    for i,v in enumerate(o['step3']): c[(i,i+3)]=v
    k=canon(c,6); print(' his orbit',o['sides'],o['step2'],o['step3'],'-> in my survivors:',k in surv, 'R6' if k==R6 else ('R7-' if k==R7m else 'other'))
print('== N=7, D=4, unique diameter (0,3)')
S=load(OUT+'ord_7_4_g3.txt',7)
hc=json.load(open(DL+'k7_D4_exhaustive_certificate.json'))['gap_3']
his=[{tuple(map(int,k.split('-'))):v for k,v in x['edge_colors'].items()} for x in hc['fishburn_compatible']+hc['fishburn_eliminated']]
def refl(c): # reflection i->3-i mod 7 fixes pair {0,3}
    return {tuple(sorted(((3-i)%7,(3-j)%7))):v for (i,j),v in c.items()}
for c,b in S:
    pa=prof(c,[1,2,3,4,5,6],3); pb=prof(c,[0,1,2,4,5,6],3)
    fa=sorted(pa,reverse=True) in ([6,6,3],[5,5,5]); fb=sorted(pb,reverse=True) in ([6,6,3],[5,5,5])
    match=[i for i,h in enumerate(his) if h==c or h==refl(c)]
    sides=[c[tuple(sorted((i,(i+1)%7)))] for i in range(7)]; st2=[c[tuple(sorted((i,(i+2)%7)))] for i in range(7)]
    print(' B',b,'profile all',prof(c,range(7),4),'H-0',pa,'H-3',pb,'Fishburn both',fa and fb,'sides',sides,'step2',st2,'matches his #',match)
for g in (1,2):
    print(' gap',g,'solutions',sum(1 for _ in open(OUT+f'ord_7_4_g{g}.txt')))
