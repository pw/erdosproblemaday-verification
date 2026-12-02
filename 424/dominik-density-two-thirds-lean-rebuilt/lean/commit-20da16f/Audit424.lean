import E424.Main
import FormalConjectures.ErdosProblems.«424»

-- erdos tick 2026-12-01: the submitted theorem proves EXACTLY Formal Conjectures' statement (checked by the kernel).
example : type_of% @Erdos424.erdos_424.variants.exact_density := E424.exact_density

-- E424.A is FC's generatedSet by definition.
example : E424.A = Erdos424.generatedSet := rfl

-- the density-2/3 statement, restated on FC's set
example : Erdos424.generatedSet.HasDensity (2 / 3) := E424.hasDensity_two_thirds

#print axioms E424.exact_density
#print axioms E424.hasDensity_two_thirds
