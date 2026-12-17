import Counting
open Erdos406.Counting
-- NEGATIVE CONTROL 3: multiplier u = 0 (count = X, bound false for X > 2.8e5). Must FAIL.
example (a X : ℕ) (hX : 2 ≤ X) : (cleanCount 0 a X : ℝ) ≤ 200 * (X : ℝ) ^ beta :=
  cleanCount_le_exact (by norm_num) a X hX
