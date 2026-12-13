import Solution
open scoped Nat
namespace FC373c
-- control: drop the "n-1 > a1" condition (then (n, [n]) is a solution for every n ≥ 2, so the set is infinite)
abbrev S : Set (ℕ × List ℕ) :=
  {(n, l) | n ! = (l.map Nat.factorial).prod ∧ l.Pairwise (· ≥ ·)
    ∧ ∀ a ∈ l, 1 < a }
theorem erdos_373 : S.Finite := Erdos373.erdos_373
end FC373c
