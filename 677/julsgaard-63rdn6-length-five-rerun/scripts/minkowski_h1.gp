\\ Independent unconditional check that a number field has class number 1:
\\ every prime ideal of norm <= Minkowski bound gets an explicit generator g,
\\ verified exactly by idealhnf(nf,g) == P (bnf used only to FIND g).
\\ Also: maximal order certified (nfcertify), disc factored, and 2-saturation
\\ of <-1, fu> by testing all 2^(r+1)-1 products for squareness.
default(recover, 0);
checkh1(pol,label)={
  my(nf = nfinit(pol), n = poldegree(pol), r2 = nf.sign[2], d = nf.disc);
  if (#nfcertify(nf), error(label, ": maximal order not certified"));
  print(label, ": deg ", n, " sign ", nf.sign, " disc ", d, " = ", factor(d));
  my(M = floor(n!/n^n * (4/Pi)^r2 * sqrt(abs(d))));
  print(label, ": Minkowski bound ", M);
  my(bnf = bnfinit(nf, 1), cnt = 0, bad = 0);
  forprime(p = 2, M,
    my(dec = idealprimedec(nf, p));
    for (i = 1, #dec,
      my(P = dec[i]);
      if (idealnorm(nf, P) > M, next);
      my(res = bnfisprincipal(bnf, P, 1));
      if (#res[1] && res[1] != vector(#res[1])~, bad++; next);
      my(g = res[2]);
      if (idealhnf(nf, g) != idealhnf(nf, P), bad++; next);
      cnt++));
  print(label, ": prime ideals of norm <= M with verified generator: ", cnt, "; failures: ", bad);
  if (bad, error(label, ": NOT class number one (or generator not found)"));
  my(U = concat([-1], apply(u -> nfalgtobasis(nf, u), bnf.fu)));
  my(r = #U, sq = 0);
  forvec(ee = vector(r, i, [0,1]), if (ee != vector(r), my(xx = nffactorback(nf, U, ee)); if (#nfroots(nf, x^2 - lift(nfbasistoalg(nf, xx))), sq++)));
  print(label, ": unit products that are squares: ", sq, " (of ", 2^r - 1, ")");
  if (sq, error(label, ": units not 2-saturated"));
  print(label, ": CLASS NUMBER ONE CERTIFIED BY MINKOWSKI + EXPLICIT GENERATORS");
};
