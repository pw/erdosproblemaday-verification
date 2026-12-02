# log( X(n) / T(n) ), X = e^{5/6-n/2}(n!)^{3n}/(n^2)!, T = Timashov via R_n form (as transcribed by Mejia/Stones)
from mpmath import mp, mpf, loggamma, log, pi, sqrt
mp.dps = 60
def lf(m): return loggamma(m+1)
def logX(n): return mpf(5)/6 - mpf(n)/2 + 3*n*lf(n) - lf(n*n)
def logT(n): return lf(n) + lf(n-1) + log(mpf(1)/2) + mpf(3*n)/2*log(2*pi) - 2*mpf(n)**2 + mpf(3*n)/2 - 1 + (mpf(n)**2 - mpf(n)/2 - 1)*log(n)
for n in [11, 100, 10**4, 10**6, 10**8]: print(n, float(logX(n) - logT(n)))
print("predicted limit 25/12 - log(pi sqrt(2pi)) =", float(mpf(25)/12 - log(pi*sqrt(2*pi))))
