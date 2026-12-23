# log-space check of the parameter inequalities, k = e^L
from math import exp, log
for L in [100,256,400,1000,1400]:
    k=exp(L); D=k**0.5/L**3; H=D*L**2; eps=L**-0.25; logq=k*L/D; pk=L**6*k**0.5
    logp=6*log(L)-L/2
    print(L, "words/eps2k=%.3g"%(D*(H*L+L)/(eps**2*k)),
      "DL/eps2H=%.3g"%(D*L/(eps**2*H)),
      "(DL+6logq)/(pk/2)=%.3g"%((D*L+6*logq)/(pk/2)),
      "centre exponent/k=%.3g"%((2*D*logq+k*log(2)-eps*H/2*(logq-2*L))/k),
      "exponent=%.4g"%(-(0.5-2*eps)*logp/L))
