# Independent check for Erdos 635 closed form: exact MIS of the forbidden-pair graph via OR-tools CP-SAT.
import sys, time
from ortools.sat.python import cp_model
def edges(t,N):
    E=[]
    for d in range(max(t,1),N+1):
        for k in range(1,N//d):
            a,b=k*d,(k+1)*d
            if b<=N: E.append((a,b))
    return E
def mis(t,N):
    if N==0: return 0
    m=cp_model.CpModel(); x=[None]+[m.NewBoolVar(f"x{i}") for i in range(1,N+1)]
    for a,b in edges(t,N): m.AddBoolOr([x[a].Not(),x[b].Not()])
    m.Maximize(sum(x[1:])); s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=600
    st=s.Solve(m); assert st==cp_model.OPTIMAL,(t,N,st)
    # independent re-check of the returned set against the definition (b-a>=t and (b-a)|b)
    A=[i for i in range(1,N+1) if s.Value(x[i])]
    for i in A:
        for j in A:
            if j>i and j-i>=t: assert j%(j-i)!=0
    return int(s.ObjectiveValue())
def C(t,N,a,b): return max(0, N//b - (-(-t//a)) + 1)
def Q(t,N,a,b): return C(t,N,a,b)-C(t,N,4*a,4*b)-C(t,N,5*a,5*b)+C(t,N,20*a,20*b)
def closed(t,N,drop90=False):
    v=(N+1)//2+min(N//2,t-1)+C(t,N,2,8)-C(t,N,8,40)-Q(t,N,6,32)
    return v if drop90 else v-Q(t,N,90,512)
def lean_closed(t,N):  # natural-subtraction form exactly as in Lean closedForm
    sub=lambda x,y: max(0,x-y)
    Cl=lambda a,b: sub(N//b+1,(t+(a-1))//a)
    Ql=lambda a,b: sub(Cl(a,b)+Cl(20*a,20*b), Cl(4*a,4*b)+Cl(5*a,5*b))
    return (N+1)//2+(min(N//2,t-1)+sub(Cl(2,8),Cl(8,40)+(Ql(6,32)+Ql(90,512))))
if __name__=="__main__":
    mode=sys.argv[1]
    bad=0; n=0; t0=time.time()
    if mode=="grid":
        T=int(sys.argv[2])
        for t in range(1,T+1):
            for N in range(0,6*t):
                m=mis(t,N); c=closed(t,N); l=lean_closed(t,N); n+=1
                if not (m==c==l): bad+=1; print("MISMATCH",t,N,m,c,l,flush=True)
            print("t",t,"done",n,"cases",round(time.time()-t0),"s",flush=True)
    elif mode=="points":
        for s in sys.argv[2:]:
            t,N=map(int,s.split(","))
            m=mis(t,N); c=closed(t,N); l=lean_closed(t,N); d=closed(t,N,True); n+=1
            print(t,N,"mis",m,"closed",c,"lean",l,"withoutQ90",d,"OK" if m==c==l else "MISMATCH",round(time.time()-t0),"s",flush=True)
            bad+= m!=c or m!=l
    print("TOTAL",n,"mismatches",bad)
if __name__=="__main__" and sys.argv[1]=="band":
    T0,T1,lo=map(int,sys.argv[2:5]); n=bad=0; t0=time.time()
    for t in range(T0,T1+1):
        for N in range(lo*t,6*t):
            m=mis(t,N); c=closed(t,N); l=lean_closed(t,N); n+=1
            if not (m==c==l): bad+=1; print("MISMATCH",t,N,m,c,l,flush=True)
        if t%10==0: print("t",t,"done",n,"cases",round(time.time()-t0),"s",flush=True)
    print("BAND TOTAL",n,"mismatches",bad)
