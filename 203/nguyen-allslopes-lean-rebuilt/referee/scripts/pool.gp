\\ Seat A: independent pool for e_p <= D via PARI factor of g_d = gcd(2^d-1,3^d-1),
\\ discrete logs w.r.t. a primitive root (route differs from submitter's sympy/strip method).
default(factor_proven, 1);
D = eval(getenv("DMAX"));
out = getenv("OUTF");
S = Map();
{
for (d = 1, D,
  M = 2^d - 1;
  g = gcd(M, lift(Mod(3, M)^d) - 1);
  if (g > 1,
    F = factor(g)[,1];
    for (i = 1, #F, p = F[i]; if (!mapisdefined(S, p), mapput(S, p, d)))));
}
P = Vec(S);  \\ keys
print("distinct primes: ", #P);
{
for (i = 1, #P,
  p = P[i];
  o2 = znorder(Mod(2, p)); o3 = znorder(Mod(3, p)); e = lcm(o2, o3);
  if (e > D, error("order exceeds D at ", p));
  gr = znprimroot(p); a = znlog(2, gr); b = znlog(3, gr);
  ii = gcd(gcd(a, b), p - 1);
  if ((p - 1) / ii != e, error("subgroup order mismatch at ", p));
  write(out, p, " ", e, " ", o2, " ", o3, " ", (a / ii) % e, " ", (b / ii) % e));
}
