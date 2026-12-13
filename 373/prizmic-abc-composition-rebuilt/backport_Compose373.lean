import Erdos373Abc
import OAI.NumberTheory.ABC.Main

/-! Main seat, erdosproblemaday.com, 2026-12-13. `FC373.S` is copied verbatim from
formal-conjectures (origin/main 8d74a57) FormalConjectures/ErdosProblems/373.lean; the theorem
statement is FC's `Erdos373.erdos_373`. OpenAI's abc: openai/math 0a7d702, files unmodified
(git blob hashes compared). Proof of abc ⇒ finiteness: M. V. Prizmic, erdos373-abc-lean 7645045. -/

open scoped Nat

namespace FC373

abbrev S : Set (ℕ × List ℕ) :=
  {(n, l) | n ! = (l.map Nat.factorial).prod ∧ l.Pairwise (· ≥ ·)
    ∧ l.headI < (n - 1 : ℕ) ∧ ∀ a ∈ l, 1 < a }

theorem erdos_373 : S.Finite :=
  Erdos373Abc.finite_of_abc (fun ε hε => OAI.NumberTheory.ABC.abc ε hε)

end FC373

#print axioms FC373.erdos_373
