import Counting
open Erdos406.Counting
-- NEGATIVE CONTROL 4: exponent 1/2. Must FAIL.
example (X : ℕ) (hX : 2 ≤ X) : (ordinaryCount X : ℝ) ≤ 200 * (X : ℝ) ^ (1/2 : ℝ) := ordinaryCount_le_rounded X hX
