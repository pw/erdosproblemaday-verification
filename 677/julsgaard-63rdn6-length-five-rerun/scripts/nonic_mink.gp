read("minkowski_h1.gp");
small_F9 = y^9-3*y^8-6*y^6-14*y^5+168*y^4+312*y^3+774*y^2+1285*y+603;
\\ second route to the discriminant: poldisc / index^2 with the index from nfbasis
nf = nfinit(small_F9);
print("poldisc = ", factor(poldisc(small_F9)));
print("index [Z_F : Z[y]] = ", nf.index, "  poldisc/index^2 = ", poldisc(small_F9)/nf.index^2);
checkh1(small_F9, "nonic F");
