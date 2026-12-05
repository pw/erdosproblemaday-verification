# #1131 numerics by the main seat (2026-12-05, float64; orientation, not proof)
I(x) = \int_{-1}^1 sum_k l_k(x)^2 dx, Gauss–Legendre with n+3 points (exact), barycentric l_k. Scripts check.py, opt2.py, jac.py, jac2.py.
n(2-I):            n=10      20       40       80       100      160
Rohan omega_n      1.0915  1.0673   1.0550   1.0488   1.0476   1.0458   (decreasing; claimed liminf >= 1.042684)
Sean T_n-T_{n-2}/6 1.0100  1.0328   1.0442   1.0499            1.0527   (increasing; Lean claim >= 106/105 for N>=24780)
Lobatto            1.0526(19)…  = 2n/(2n-1) exactly (ESVV94 upper bound 2-2/(2n-1))
Legendre zeros     0 (Gauss exactness)
Local optimum (BFGS, symmetric, two starts agree): n=10 1.108410, 20 1.099531, 30 1.097358, 40 1.096421, 60 1.095584, 80 1.095204, 120 1.094850
Family {±1} ∪ zeros of Jacobi P^{(a,a)}_{n-2}: best a = 1.2357(20), 1.2424(40), 1.2460(80), 1.2473(120), 1.2484(200) -> 5/4?
  a = 5/4 fixed: n(2-I) = 1.09494(100) 1.094563(200) 1.094387(400) 1.094302(800); Richardson in 1/n -> ~1.09422
  i.e. the optimal constant appears to be about 1.0942–1.0943 (local optimum only; global optimality not checked)
