import Solution
open scoped Nat
namespace FC373
-- verbatim from FC FormalConjectures/ErdosProblems/373.lean (9c07ad1)
abbrev S : Set (ℕ × List ℕ) :=
  {(n, l) | n ! = (l.map Nat.factorial).prod ∧ l.Pairwise (· ≥ ·)
    ∧ l.headI < (n - 1 : ℕ) ∧ ∀ a ∈ l, 1 < a }
theorem erdos_373 : S.Finite := Erdos373.erdos_373
end FC373
#print axioms FC373.erdos_373
