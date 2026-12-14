# Seat T exact checker for #670 grid certificates: points = integer numerators over denominator Q in Z^d.
# Separation tested on ALL pairs of distinct unordered edges (not adjacent-sorted), via a<=b:
#   sqrt(b)-sqrt(a) > Q  <=>  b-a-Q^2 > 0 and (b-a-Q^2)^2 > 4 Q^2 a     (a,b = squared numerator lengths)
import json, sys, itertools
from fractions import Fraction
def check(pts, Q, cap):
    n=len(pts); pts=[tuple(p) for p in pts]
    if len(set(pts))!=n: return False,"duplicate point"
    E=[sum((x-y)**2 for x,y in zip(p,q)) for p,q in itertools.combinations(pts,2)]
    if any(e<=Q*Q for e in E): return False,"edge length <= 1"
    Es=sorted(E)
    for i in range(len(Es)):
        for j in range(i+1,len(Es)):
            a,b=Es[i],Es[j]; t=b-a-Q*Q
            if not (t>0 and t*t>4*Q*Q*a): return False,f"gap <=1 between sq-lengths {a},{b}"
    # diameter <= cap*n^2  <=>  max sq numerator <= Q^2 cap^2 n^4
    cap=Fraction(cap)
    if Fraction(max(E)) > Q*Q*cap*cap*n**4: return False,"diameter too big"
    return True,"ok"
if __name__=="__main__":
    d=json.load(open(sys.argv[1])); cap=Fraction(d['cap'][0],d['cap'][1])
    print("given example:",check(d['points'],d['q'],cap))
    # own positive control: Golomb-ruler-like points 0,1,3,7 scaled by 2 (all diffs distinct, gaps >=2>1) in R^5, Q=27
    P=[[27*2*x,0,0,0,0] for x in (0,1,3,7)]
    print("own positive (0,2,6,14):",check(P,27,Fraction(1)))
    # negative controls
    bad=[p[:] for p in d['points']]; bad[1][0]=27   # point at 27/27=1: edges 27 and 85.. gap(28? ) ; 0-1 length exactly 1 -> must fail
    print("neg1 (edge length exactly 1):",check(bad,d['q'],cap))
    bad=[p[:] for p in d['points']]; bad[3][0]=139  # 139: edges 139,111,27(..)->some gap<=27
    print("neg2 (moved last point):",check(bad,d['q'],cap))
    P2=[[27*x,0,0,0,0] for x in (0,1,3,7)]  # diffs 1,2,3,4,6,7: gaps exactly 1 (not >1)
    print("neg3 (gaps exactly 1):",check(P2,27,Fraction(1)))
    print("neg4 (cap too small):",check(d['points'],d['q'],Fraction(1,20)))
