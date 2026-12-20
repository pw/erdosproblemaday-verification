from mpmath import mp, mpf, binomial
mp.dps=60
k=2**15; r=k-1; N=35800000000; q=13367
def isprime(n):
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return n>1
print('q prime',isprime(q))
h=[mpf(1),mpf(1),mpf(1)/2,mpf(5)/18*mpf(37)/36,mpf(1)/4,mpf(1)/16,mpf(1)/32]
def g(n,j): return sum(h[d]*binomial(n,d)*mpf(q)**(-d)*(1-mpf(1)/q)**(n-d) for d in range(j,7))
m=(1-binomial(r,2)/N)*(1-mpf(1)/(q-1)-mpf(N)/q**3)*g(r,0)/q
print('k*marg',m*k,' (claim >1.2473, p=1.247/k)')
t4=mpf(k)*(k-1)/(8*q**2*binomial(k,4))*(g(r-1,1)**2+mpf(r-1)/q**2)
print('k^4 4-face',t4*k**4,' (claim <3.47)')
p=mpf('1.247')/k
print('w2 check',3*p*k**2/r,'<=3.75 ; w3',6*p*k**3/(r*(r-1)),'<=7.5')
