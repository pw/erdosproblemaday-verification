import Solution
open AdditiveCombinatorics Nat Filter
-- POSITIVE (reducible transparency): FC variant statement text, closed by their theorem
example : ∀ ε > (0 : ℝ), (fun n : ℕ ↦ (sumRep {n | Powerful n} n : ℝ)) =O[atTop]
      fun n : ℕ ↦ (n : ℝ) ^ ((7 : ℝ) / 18 + ε) := by
  with_reducible exact Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
example : Nat.Powerful 0 := by simp [Nat.Full]
example : Nat.Powerful 1 := by simp [Nat.Full]
