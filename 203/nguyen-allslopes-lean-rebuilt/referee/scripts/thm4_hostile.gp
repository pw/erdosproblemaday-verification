\\ Seat A: brute-force test of Theorem 4 on small HNF cosets.  For each m, HNF (a1,a2,b2), base point (k0,l0),
\\ factor P = 1 + 2^k0*3^l0*m * x^a1 * y^a2 * z^b2 over Q and compare reducibility with the theorem's criterion.
ispow(m, q) = ispower(m, q);
pred(m, a1, a2, b2, k0, l0) = {
  my(d = gcd(gcd(a1, a2), b2));
  forprime(q = 3, d, if (d % q == 0 && k0 % q == 0 && l0 % q == 0 && ispow(m, q), return(1)));
  if (d % 4 == 0 && k0 % 4 == 2 && l0 % 4 == 0 && ispow(m, 4), return(1));
  0
};
ms = [1, 5, 25, 125, 625, 5^6, 7^5, 5^12];
B = eval(getenv("BMAX"));
n = 0; bad = 0; red = 0;
{
for (im = 1, #ms, m = ms[im];
 for (a1 = 1, B, for (a2 = 0, a1 - 1, for (b2 = 1, B,
  for (k0 = 0, B - 1, for (l0 = 0, B - 1,
    C = 2^k0 * 3^l0 * m;
    P = 1 + C * x^a1 * y^a2 * z^b2;
    r = (matsize(factor(P))[1] > 1 || factor(P)[1, 2] > 1);
    n++; red += r;
    if (r != pred(m, a1, a2, b2, k0, l0), bad++; if (bad < 10, print("MISMATCH m=", m, " hnf=", [a1, a2, b2], " t=", [k0, l0], " reducible=", r)))))))));
}
print("cases ", n, "  reducible ", red, "  mismatches ", bad);
\\ negative control: a deliberately wrong criterion (drop the q | k0, q | l0 condition) must mismatch
bad2 = 0;
{
for (a1 = 1, 6, for (a2 = 0, a1 - 1, for (b2 = 1, 6, for (k0 = 0, 5, for (l0 = 0, 5,
  P = 1 + 2^k0 * 3^l0 * 125 * x^a1 * y^a2 * z^b2;
  r = (matsize(factor(P))[1] > 1);
  d = gcd(gcd(a1, a2), b2);
  if (r != (d % 3 == 0), bad2++))))));
}
print("negative-control mismatches (should be > 0): ", bad2);
