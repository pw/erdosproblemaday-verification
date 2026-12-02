import Erdos949Regular
import Erdos949Singular
import FormalConjectures.ErdosProblems.«949»

-- erdos tick 2026-12-02: the submitted theorems conclude EXACTLY Formal Conjectures' erdos_949 (checked by the kernel),
-- under the stated extra hypotheses.
open Cardinal in
example (hreg : Cardinal.continuum.{0}.IsRegular) : type_of% @Erdos949.erdos_949 :=
  Erdos949Regular.erdos_949_of_isRegular hreg

example (h : Erdos949Singular.BoundedPartition ℝ) : type_of% @Erdos949.erdos_949 :=
  Erdos949Singular.erdos_949_of_boundedPartition h

-- CH implies the regular case (aleph_1 is regular): a sanity link written by us
open Cardinal in
example (hCH : Cardinal.continuum.{0} = Cardinal.aleph 1) : type_of% @Erdos949.erdos_949 :=
  Erdos949Regular.erdos_949_of_isRegular (by rw [hCH]; exact Cardinal.isRegular_aleph_one)

#print axioms Erdos949Regular.erdos_949_of_isRegular
#print axioms Erdos949Singular.erdos_949_of_boundedPartition
#print axioms Erdos949Singular.erdos_949_of_low_rank
#print axioms Erdos949Singular.good_of_E_closed_chain
#print axioms Erdos949Singular.sharp
