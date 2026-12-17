import Counting
open Erdos406.Counting
-- NEGATIVE CONTROL 1: constant 200 -> 1 (false as a math statement: N(3)=2 > 3^beta≈1.886). Must FAIL.
example (X : ℕ) (hX : 2 ≤ X) : (ordinaryCount X : ℝ) ≤ 1 * (X : ℝ) ^ beta := ordinaryCount_le_exact X hX
