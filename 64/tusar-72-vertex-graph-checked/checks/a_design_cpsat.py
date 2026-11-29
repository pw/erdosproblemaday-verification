"""CP-SAT version of the Petersen design search (library: U1, K3, H7 x3 orientations, H8* x3 orientations).
Lifted lengths of a base cycle = interval [r+sum min, r+sum max]; require it to avoid 4, 8, 16.
Minimise the order; then (optionally) test feasibility at order <= BOUND."""
import sys
ARGS=sys.argv[:]; sys.argv=[sys.argv[0]]
exec(open('scripts/a_design_search2.py').read().split("order=[0,1,2,3,4,5,7,9,6,8]")[0])
from ortools.sat.python import cp_model
M=cp_model.CpModel()
x={(v,o):M.NewBoolVar(f'x{v}_{o}') for v in P for o in range(len(IOPT[v]))}
for v in P: M.AddExactlyOne(x[v,o] for o in range(len(IOPT[v])))
for ci,c in enumerate(cycles):
    r=len(c)
    lo=r+sum(IOPT[c[k]][o][2][(c[k-1],c[(k+1)%r])][0]*x[c[k],o] for k in range(r) for o in range(len(IOPT[c[k]])))
    hi=r+sum(IOPT[c[k]][o][2][(c[k-1],c[(k+1)%r])][1]*x[c[k],o] for k in range(r) for o in range(len(IOPT[c[k]])))
    z=[M.NewBoolVar(f'z{ci}_{j}') for j in range(3)]
    M.AddExactlyOne(z)
    M.Add(hi<=7).OnlyEnforceIf(z[0])
    M.Add(lo>=9).OnlyEnforceIf(z[1]); M.Add(hi<=15).OnlyEnforceIf(z[1])
    M.Add(lo>=17).OnlyEnforceIf(z[2])
size=sum(IOPT[v][o][1]*x[v,o] for v in P for o in range(len(IOPT[v])))
mode=ARGS[1] if len(ARGS)>1 else "min"
if mode=='min':
    M.Minimize(size)
else:
    M.Add(size<=int(ARGS[2]))
S=cp_model.CpSolver(); S.parameters.num_workers=1; S.parameters.max_time_in_seconds=1500
st=S.Solve(M)
print('status',S.StatusName(st))
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    print('order',int(S.Value(size)), 'bound', S.BestObjectiveBound() if mode=='min' else '')
    print({v:IOPT[v][o][0] for v in P for o in range(len(IOPT[v])) if S.Value(x[v,o])})
