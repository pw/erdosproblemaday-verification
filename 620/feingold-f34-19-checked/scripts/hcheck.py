import sys, importlib.util, itertools, subprocess
spec=importlib.util.spec_from_file_location("sub","/home/exedev/MathDyad/subs-1214/C/scripts/verify_and_emit_620.py")
sub=importlib.util.module_from_spec(spec); spec.loader.exec_module(sub)
def g6(n,E):
    s=set((min(a,b),max(a,b)) for a,b in E); bits=[1 if (i,j) in s else 0 for j in range(1,n) for i in range(j)]
    bits+= [0]*((-len(bits))%6); return chr(n+63)+"".join(chr(63+int("".join(map(str,bits[i:i+6])),2)) for i in range(0,len(bits),6))
tot=0
for d in range(4,9):
    hs=sub.enum_triangle_free(d)
    for E in hs:
        S=set(map(tuple,E)); assert not any((a,b) in S and (a,c) in S and (b,c) in S for a,b,c in itertools.combinations(range(d),3))
    theirs="\n".join(g6(d,E) for E in hs)+"\n"
    can=lambda txt: set(subprocess.run(["nauty-labelg","-q"],input=txt,capture_output=True,text=True).stdout.split())
    ct=can(theirs); cg=can(subprocess.run(["nauty-geng","-tq",str(d)],capture_output=True,text=True).stdout)
    print(d,len(hs),len(ct),len(cg),ct==cg); tot+=len(hs)
print("total",tot)
