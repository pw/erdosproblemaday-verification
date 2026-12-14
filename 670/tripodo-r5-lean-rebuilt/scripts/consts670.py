# Seat T independent recomputation of the #670 R^5 constants (mpmath quadrature at 50 digits; not their rational enclosures)
from mpmath import mp, mpf, sin, cos, sqrt, quad, findroot, log
mp.dps = 50
seeds = {'A': dict(R='0.49764',P='0.34083',w='2.46051',phi='-0.36416',C='0.0002',h='0.66308',g='1.000002',b='0.500006',J=10**6),
         'B': dict(R='0.49848',P='0.34336',w='2.4575',phi='-0.36611',C='0.012',h='0.66459',g='1.002',b='0.5016',J=10**4)}
for name, s in seeds.items():
    R,P,w,phi,C,h,g,b = [mpf(s[k]) for k in ('R','P','w','phi','C','h','g','b')]; J=s['J']
    lam = g/h; Ec = 2*R**2+P**2+C**2
    th = lambda t: phi + w*(t-mpf(3)/4)
    E = lambda t: Ec + 2*R*P*sin(th(t))
    S0p = lambda t: R*P*w*cos(th(t))
    gg = lambda t: lam*(E(t)+h**2)/2
    W0p = lambda t: S0p(t)/gg(t)
    # nu = 1/2 + int_{1/2}^1 min(1, W0'/beta)
    f = lambda t: min(mpf(1), W0p(t)/b)
    # split at crossings
    cr = []
    for x0 in (mpf('0.6014'), mpf('0.9529')):
        cr.append(findroot(lambda t: W0p(t)-b, x0))
    pts = [mpf('0.5')] + cr + [mpf(1)]
    nu = mpf('0.5') + sum(quad(f, [pts[i], pts[i+1]]) for i in range(len(pts)-1))
    J0half = 2*R*sin(w/4)
    Ehalf, E1 = sqrt(E(mpf('0.5'))), sqrt(E(mpf(1)))
    nat_slope = R*w*cos(w/4)
    # mixed slope lower bound: min over t in [1/2,1] of g(t)/sqrt(E(t)) ; AM-GM says >= gamma
    mix = min(gg(mpf(0.5)+mpf(i)/2000)/sqrt(E(mpf(0.5)+mpf(i)/2000)) for i in range(1001))
    print(f"seed {name}: |theta| at 0.495,1.005 = {float(th(mpf('0.495'))):.6f},{float(th(mpf('1.005'))):.6f}")
    print(f"  crossings {[float(c) for c in cr]}")
    print(f"  nu = {mp.nstr(nu,15)}")
    print(f"  J0(1/2)={mp.nstr(J0half,10)}  sqrtE(1/2)={mp.nstr(Ehalf,10)}  sqrtE(1)={mp.nstr(E1,10)}")
    print(f"  native slope Rw cos(w/4) = {mp.nstr(nat_slope,12)}   mixed slope min g/sqrtE = {mp.nstr(mix,12)}")
    print(f"  row spacing (1-3/J)beta = {mp.nstr((1-mpf(3)/J)*b,10)}")
    print(f"  coefficient sqrtE(1)/nu^2 = {mp.nstr(E1/nu**2,12)}")
    if name=='A': print("  paper's chain 0.834086/0.98954^2 =", mp.nstr(mpf('0.834086')/mpf('0.98954')**2,12))
    if name=='B':
        for Q,sig,eps in ((10**6,'0.99904','0.00000112'),(27,'1.165','0.04141')):
            sig=mpf(sig); eps=mpf(eps)
            print(f"  Q={Q}: sqrt5/(2Q)={mp.nstr(sqrt(5)/(2*Q),8)} <= eps {eps}? {sqrt(5)/(2*Q)<=eps};  sigma*rho-4eps={mp.nstr(sig*mpf('1.00097')-4*eps,12)}; cap coeff sigma*0.836137*(10002/9894)^2={mp.nstr(sig*mpf('0.836137')*(mpf(10002)/9894)**2,12)};  ideal sigma*sqrtE1/nu^2={mp.nstr(sig*E1/nu**2,12)}")
