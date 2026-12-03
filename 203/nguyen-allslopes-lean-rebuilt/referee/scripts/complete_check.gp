\\ Seat A completeness checker: for every d <= D, g_d = gcd(2^d-1,3^d-1) must be fully explained by the pool primes p with e_p | d.
D = eval(getenv("DMAX")); f = getenv("POOLF"); drop = eval(getenv("DROP"));
L = readvec(f);  \\ file lines are "p e ..." -> read as vectors via strsplit
byE = vector(D, i, List());
{
  my(lines = externstr(Str("cat ", f)));
  for (i = 1, #lines, my(t = strsplit(lines[i], " "), p = eval(t[1]), e = eval(t[2]));
    if (p != drop, listput(byE[e], p)));
}
bad = 0;
{
for (d = 1, D,
  M = 2^d - 1; g = gcd(M, lift(Mod(3, M)^d) - 1);
  fordiv(d, e, for (i = 1, #byE[e], p = byE[e][i]; while (g % p == 0, g /= p)));
  if (g != 1, bad++; if (bad < 4, print("unexplained cofactor at d=", d, ": ", g))));
}
print("pool ", f, " drop=", drop, " -> unexplained d count: ", bad);
