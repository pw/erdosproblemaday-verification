import OAI.NumberTheory.ABC.Main
namespace FCABC
-- verbatim from FC FormalConjectures/Wikipedia/ABC.lean (9c07ad1)
def radical (n : ℕ) : ℕ := n.primeFactors.prod id
theorem abc (ε : ℝ) (hε : 0 < ε) :
    {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
    a + b = c ∧ (radical <| a * b * c : ℝ)^(1 + ε) < c}.Finite :=
  OAI.NumberTheory.ABC.abc ε hε
end FCABC
#print axioms FCABC.abc
