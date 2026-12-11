# Second exact method: CNF "independent set of size >= k" (Sinz sequential counter), solved by cadical.
import sys, os, subprocess, tempfile
def loadmat(p):
    L=open(p).read().split(); n=int(L[0]); return [[int(c) for c in L[1+i]] for i in range(n)]
def cnf(A, k):
    n=len(A); cl=[]
    x=lambda i:i+1
    for i in range(n):
        for j in range(i+1,n):
            if A[i][j]: cl.append([-x(i),-x(j)])
    # at least k of x  <=> at most n-k of y_i=not x_i ; sequential counter on literals -x_i
    K=n-k; lits=[-x(i) for i in range(n)]; nv=n
    if K < 0: return None, nv
    if K == 0:
        for l in lits: cl.append([-l])
        return cl, nv
    s=[[0]*(K+1) for _ in range(n)]
    for i in range(n):
        for j in range(1,K+1): nv+=1; s[i][j]=nv
    cl.append([-lits[0], s[0][1]])
    for j in range(2,K+1): cl.append([-s[0][j]])
    for i in range(1,n):
        cl.append([-lits[i], s[i][1]]); cl.append([-s[i-1][1], s[i][1]])
        for j in range(2,K+1):
            cl.append([-lits[i], -s[i-1][j-1], s[i][j]]); cl.append([-s[i-1][j], s[i][j]])
        cl.append([-lits[i], -s[i-1][K]])
    return cl, nv
def solve(A, k, tag, tmo=3000):
    cl,nv=cnf(A,k); n=len(A)
    fd,p=tempfile.mkstemp(suffix='.cnf',dir=os.path.expanduser('~/MathDyad/subs-1211/R159/cnf')); 
    with os.fdopen(fd,'w') as f:
        f.write(f'p cnf {nv} {len(cl)}\n'); f.writelines(' '.join(map(str,c))+' 0\n' for c in cl)
    r=subprocess.run(['bash','-c',f'ulimit -v 8000000; exec timeout {tmo} nice -n 19 cadical -q {p}'],capture_output=True,text=True)
    out=r.stdout; os.remove(p)
    if 's UNSATISFIABLE' in out: return 'UNSAT', None
    if 's SATISFIABLE' in out:
        vals=set(int(t) for l in out.split('\n') if l.startswith('v') for t in l.split()[1:])
        S=[i for i in range(n) if (i+1) in vals]
        ok = len(S)>=k and all(not A[a][b] for a in S for b in S if a<b)
        return 'SAT', (len(S), ok)
    return 'UNKNOWN(rc=%d)'%r.returncode, None
if __name__=='__main__':
    p=sys.argv[1]; ks=list(map(int,sys.argv[2:]))
    A=loadmat(p)
    for k in ks:
        print(os.path.basename(p), f'indep set of size >= {k}:', *solve(A,k,os.path.basename(p)), flush=True)
