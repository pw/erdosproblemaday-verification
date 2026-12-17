# Independent recomputation of the two transfer constants (S: all three children, L: pair) and beta.
# Route: Chebyshev-Nystrom discretisation of the operators on [0,1/2], dominant eigenvalue; no use of the
# submitter's polynomial w.  Then beta from the Lean formula with (a) the Lean rationals, (b) our eigenvalues.
import numpy as np, mpmath as mp
def cheb_nodes(n, a=0.0, b=0.5):
    k=np.arange(n); x=np.cos(np.pi*(2*k+1)/(2*n)); return (a+b)/2+(b-a)/2*x
def bary_weights(n):
    k=np.arange(n); return (-1)**k*np.sin(np.pi*(2*k+1)/(2*n))
def interp_matrix(nodes, w, pts):
    # rows: points, cols: basis
    M=np.zeros((len(pts),len(nodes)))
    for i,p in enumerate(pts):
        d=p-nodes
        j=np.where(np.abs(d)<1e-15)[0]
        if len(j): M[i,j[0]]=1.0; continue
        t=w/d; M[i]=t/t.sum()
    return M
children={'L':lambda x:x/3,'M':lambda x:(1+x)/3,'R':lambda x:(1-x)/3}
def op(n, which, scale):
    x=cheb_nodes(n); w=bary_weights(n); A=np.zeros((n,n))
    for c in which:
        y=children[c](x); A+=scale*np.cos(np.pi*y)[:,None]*interp_matrix(x,w,y)
    return A
def rho(A):
    ev=np.linalg.eigvals(A); return max(abs(ev))
for n in (16,32,64,96):
    S=rho(op(n,'LMR',1/3)); LR=rho(op(n,'LR',1/2)); LM=rho(op(n,'LM',1/2)); MR=rho(op(n,'MR',1/2))
    print(f"n={n:3d}  S={S:.13f}  pair LR={LR:.13f} LM={LM:.13f} MR={MR:.13f}")
# sanity (positive control): with weight 1 instead of cos the 3-child operator has rho = 1 exactly
x=cheb_nodes(32); w=bary_weights(32); A=sum(interp_matrix(x,w,children[c](x)) for c in 'LMR')/3
print("control rho(averaging op, weight 1) =", rho(A))
mp.mp.dps=40
def beta_of(L,S):
    delta=mp.log(L/S)/mp.log(3); gamma=L**(1/(1-delta)); D=9*gamma
    return delta,gamma,D,mp.log(4*gamma)/mp.log(D)
Lq=mp.mpf(318810)/400000; Sq=mp.mpf(648316)/1000000
d,g,D,b=beta_of(Lq,Sq)
print("Lean constants: delta=",mp.nstr(d,15)," gamma=",mp.nstr(g,15)," D=",mp.nstr(D,15)," beta=",mp.nstr(b,15))
print("enclosure 0.57716455<beta<0.57716456 :", mp.mpf('0.57716455')<b<mp.mpf('0.57716456'))
n=96; S=rho(op(n,'LMR',1/3)); L=max(rho(op(n,'LR',1/2)),rho(op(n,'LM',1/2)),rho(op(n,'MR',1/2)))
d2,g2,D2,b2=beta_of(mp.mpf(L),mp.mpf(S))
print("our eigenvalues (fixed-pair L only): beta=",mp.nstr(b2,15))
print("log_3 2 =",mp.nstr(mp.log(2)/mp.log(3),15), " gamma=1 gives beta=",mp.nstr(mp.log(4)/mp.log(9),15))
# crossovers
a0=mp.log(2)/mp.log(3); bb=mp.mpf(577165)/10**6
print("200X^b >= X for X <=", mp.nstr(mp.mpf(200)**(1/(1-bb)),8))
print("200X^b < 2X^a0 (Lagarias Thm1.4) iff X >", mp.nstr(mp.mpf(100)**(1/(a0-bb)),8))
b0=mp.log(mp.mpf(9)/5)/mp.log(mp.mpf(27)/10)
f=lambda t: mp.log(200)+bb*t-(mp.log(4.5)+b0*t+mp.log(t))   # t=log X
print("Thaler beta0=",mp.nstr(b0,12)," crossover 200X^b < 4.5 X^b0 log X at X=",mp.nstr(mp.e**mp.findroot(f,300),8))
ya=a0-(2*a0-1)*(1-a0)/(5-2*a0); print("Han Yu exponent alpha-delta =",mp.nstr(ya,12))
