from mpmath import mp, mpf, binomial
mp.dps=50
k=mpf(16384); r=k-1; q=mpf(6563); N=mpf(6160000000)
h=[1,1,mpf(1)/2,mpf(185)/648,mpf(1)/4,mpf(9)/64,mpf(9)/64,mpf(1)/64,mpf(1)/128]
print('185/648 == (5/18)(1+1/36):', mpf(185)/648==mpf(5)/18*(1+mpf(1)/36))
g=lambda n,j: sum(h[d]*binomial(n,d)*q**-d*(1-1/q)**(n-d) for d in range(j,9))
P=(1-binomial(r,2)/N)*(1-1/(q-1)-N/q**3)*g(r,0)/q
print('k*Pprelim',k*P,'> 1.2518?',k*P>mpf('1.2518'))
p=mpf('1.2518')/k
print('k^2 3p/r',3*p/r*k**2,'<3.76; k^3 3p/C(r,2)',3*p/binomial(r,2)*k**3,'<7.52')
w4=k*(k-1)/(8*q**2*binomial(k,4))*(g(r-1,1)**2+(r-1)/q**2)
print('k^4 w4',w4*k**4,'<3.66?')
print('q prime',all(int(q)%d for d in range(2,82)))
print('final: -(k-6)p+0.246319 =',-(k-6)*p+mpf('0.246319'))
print('table sum',mpf(1)/16+mpf('.156649600')+mpf('.012416788')+mpf('.012249895')+mpf('.002502587'))
print('trunc cost',mpf(1000)/999*(22*p+k/20000000))
s=mpf('6e-13'); X=mpf(2)**72; w=[0,0,mpf('3.76')/k**2,mpf('7.52')/k**3,mpf('3.66')/k**4]
H0=max(w[b]*s**(1-b) for b in (2,3,4))
print('(19) value',(H0+12*w[2]/s+4*k*w[2])/X+mpf(8)/11+20000000*k*s)
