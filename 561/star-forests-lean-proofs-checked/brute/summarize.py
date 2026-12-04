import re,glob
from gen import formula
rows={}
for L in range(1,15):
    try: lines=open(f"upper_L{L}.txt").read().splitlines()
    except: continue
    for ln in lines:
        if " | " not in ln or not ln.endswith(tuple("0123456789")): continue
        key,rest=ln.split(" | ")
        d=dict(x.split("=") for x in rest.split())
        a=key.split(); s=int(a[0]); n=tuple(map(int,a[1:1+s])); m=tuple(map(int,a[2+s:]))
        rows[(n,m)]=dict(L=int(d["L"]),edges=int(d["edges"]),arrows=int(d["arrows"]),good=int(d["goodcolourings"]))
lower={}
for L in range(2,13):
    for ln in open(f"result_lowerL1_L{L}.txt"):
        m=re.match(r"(\(.*?\)) (\(.*?\)) L=(\d+) graphs=(\d+) arrowing=(\d+)",ln)
        n=eval(m.group(1)); mm=eval(m.group(2)); lower[(n,mm)]=(int(m.group(3)),int(m.group(4)),int(m.group(5)))
atL={}
for L in range(1,10):
    for ln in open(f"result_atL_L{L}.txt"):
        m=re.match(r"(\(.*?\)) (\(.*?\)) L=(\d+) graphs=(\d+) arrowing=(\d+)",ln)
        atL[(eval(m.group(1)),eval(m.group(2)))]=(int(m.group(4)),int(m.group(5)))
print("upper pairs",len(rows),"upper bad",sum(1 for k,v in rows.items() if not(v['arrows']==1 and v['edges']==v['L']==formula(*k) and v['good']==0)))
print("lower pairs (L<=12, L>=2)",len(lower),"lower bad",sum(1 for v in lower.values() if v[2]!=0), "formula mismatch",sum(1 for k,v in lower.items() if v[0]!=formula(*k)))
conf=[k for k in lower if k in rows and lower[k][2]==0 and rows[k]['arrows']==1]
print("pairs fully confirmed (lower at L-1 none arrow + construction arrows):",len(conf)+0, "+ L=1 pair (1),(1) trivially (empty graph, single edge)")
# graphs checked
import collections
byL=collections.Counter(); gr=0
for (k,v) in lower.items(): byL[v[0]]+=1; gr+=v[1] if False else 0
tot=0
for k,v in lower.items():
    pass
A000664=[1,1,2,5,11,26,68,177,497,1476,4613,15216,52944,193367]
tot=sum(byL[L]*A000664[L-1] for L in byL)
print("pair-graph checks (lower bound):",tot)
print("atL pairs",len(atL),"min arrowing graphs at L edges",min(v[1] for v in atL.values()),"max",max(v[1] for v in atL.values()),"pairs with 0:",sum(1 for v in atL.values() if v[1]==0))
# controls
def eq(n,m): return (n,m)
print("s=t=1 (a):")
for n in range(1,6):
    print(" ".join(f"K1,{n}/K1,{m}:{formula((n,),(m,))}=={n+m-1}:{'ok' if formula((n,),(m,))==n+m-1 else 'BAD'}" for m in range(1,6) if n+m-1<=12))
print("equal-parts (b):")
for s in range(1,5):
  for t in range(1,5):
    for n in range(1,4):
      for m in range(1,4):
        N=(n,)*s;M=(m,)*t;L=(s+t-1)*(n+m-1)
        if L<=12 and (N,M) in lower or (L==1 and False):
            print(f"  F={n}^{s} G={m}^{t}: formula={formula(N,M)} (s+t-1)(n+m-1)={L} lowerArrowing={lower[(N,M)][2]} constructionArrows={rows[(N,M)]['arrows']}")
# full table
with open("full_table.txt","w") as f:
    f.write("n m formula edges_of_construction construction_arrows graphs_with_L-1_edges arrowing_among_them\n")
    for k in sorted(rows,key=lambda k:(rows[k]['L'],k)):
        lo=lower.get(k)
        f.write(f"{k[0]} {k[1]} {rows[k]['L']} {rows[k]['edges']} {rows[k]['arrows']} {A000664[rows[k]["L"]-1] if lo else 'n/a'} {lo[2] if lo else 'n/a'}\n")
