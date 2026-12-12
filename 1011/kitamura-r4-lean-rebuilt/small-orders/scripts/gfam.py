# Build Grotzsch blow-ups G(n) per RWWY Fig.2: outer 5-cycle u1..u5, v_i ~ u_{i-1},u_{i+1}, w ~ all v_i;
# blow up each v_i into V_i (sizes sv[i]>=1) and w into W (size sw). Print graph6 for every composition.
import itertools,sys
sys.path.insert(0,'scripts'); from ctrl import g6
def build(sv,sw):
    idx=0; U=list(range(5)); idx=5; V=[]
    for s in sv: V.append(list(range(idx,idx+s))); idx+=s
    W=list(range(idx,idx+sw)); idx+=sw
    E=[(U[i],U[(i+1)%5]) for i in range(5)]
    for i in range(5):
        for x in V[i]: E+=[(x,U[(i-1)%5]),(x,U[(i+1)%5])]+[(x,w) for w in W]
    return idx,E
for n in (11,12,13,14,15,16):
    a_opts={(n-3)//2,(n-3+1)//2}
    for a in sorted(a_opts):
        sw=n-5-a
        if a<5 or sw<1: continue
        for sv in itertools.product(range(1,a+1),repeat=5):
            if sum(sv)!=a: continue
            N,E=build(sv,sw); print(n,len(E),g6(N,E))
