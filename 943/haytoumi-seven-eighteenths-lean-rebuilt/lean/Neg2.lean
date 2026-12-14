import Solution
open AdditiveCombinatorics Nat Filter
-- NEGATIVE: exponent 1/3 (the conjectured-direction strengthening) must FAIL
example : ∀ ε > (0 : ℝ), (fun n : ℕ ↦ (sumRep {n | Powerful n} n : ℝ)) =O[atTop]
      fun n : ℕ ↦ (n : ℝ) ^ ((1 : ℝ) / 3 + ε) := by
  with_reducible exact Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
-- NEGATIVE 2: 3-full numbers instead of powerful must FAIL
example : ∀ ε > (0 : ℝ), (fun n : ℕ ↦ (sumRep {n | Full 3 n} n : ℝ)) =O[atTop]
      fun n : ℕ ↦ (n : ℝ) ^ ((7 : ℝ) / 18 + ε) := by
  with_reducible exact Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
