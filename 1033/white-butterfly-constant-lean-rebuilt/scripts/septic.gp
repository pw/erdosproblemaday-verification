\\ Erdős #1033: the septic defining y0 (White, 2026). Run: gp -q scripts/septic.gp
default(realprecision, 40);
P = 384*y^7 + 1744*y^6 - 832*y^5 - 86712*y^4 + 379016*y^3 - 697963*y^2 + 617212*y - 215708;
print("irreducible over Q: ", polisirreducible(P));
print("number of real roots: ", polsturm(P));
print("real roots: ", real(select(r -> abs(imag(r)) < 1e-30, polroots(P))));
print("sign at 1463877226961/10^12 and 1463877226962/10^12: ", sign(subst(P, y, 1463877226961/10^12)), " ", sign(subst(P, y, 1463877226962/10^12)));
print("2(sqrt3-1) = ", 2*(sqrt(3)-1));
quit;
