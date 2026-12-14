import Solution
open AdditiveCombinatorics Nat Filter
#print axioms Erdos943.sumRep_le_rpow_seven_eighteenths_of_one_le
#print axioms Erdos943.sumRep_isBigO_rpow_seven_eighteenths
#print axioms Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
#print axioms Erdos943.completionBound_four
#check @Erdos943.sumRep_le_rpow_seven_eighteenths_of_one_le
example : (Nat.Powerful 0) := by decide
example : (Nat.Powerful 1) := by decide
example : (Nat.Powerful 72) := by decide
example : ¬ (Nat.Powerful 12) := by decide
example : ∀ ε > (0 : ℝ), (fun n : ℕ ↦ (sumRep {n | Powerful n} n : ℝ)) =O[atTop]
      fun n : ℕ ↦ (n : ℝ) ^ ((7 : ℝ) / 18 + ε) := Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
