import FormalConjectures.ErdosProblems.«99»
import E99Hoop.Slim.S02.End198B

open E99Hoop E99Hoop.Slim

/-- Conditional: the two certificate inequalities (`SortedCert` for the tables R and A) imply FC's exact statement. -/
theorem cond_fc (hR : SortedCert S05.W15b198.phiR) (hA : SortedCert S05.W15b198.phiA) :
    type_of% @Erdos99.erdos_99 :=
  S02.End198.erdos_99_of_certs198 hR hA

#check @E99Hoop.SortedCert
#print axioms cond_fc
#print axioms S02.End198.erdos_99_of_certs198
