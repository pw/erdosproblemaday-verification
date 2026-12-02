import Erdos725Proof
import FormalConjectures.ErdosProblems.«725»

open Filter Asymptotics

/-! erdos tick 2026-12-02 (ours): Formal Conjectures' `erdos_725`, copied with `erdos_725.answer` replaced by the
submission's `Erdos725Target.answer`, over Formal Conjectures' own `Erdos725.L`, is exactly `Erdos725Target.Statement`,
and the submitted theorem proves it. -/

example : Erdos725Target.Statement ↔ ∀ (k : ℕ → ℕ) (_hk : ∀ n, k n ≤ n),
    (fun n ↦ (Erdos725.L (k n) n : ℝ)) ~[atTop] fun n ↦ Erdos725Target.answer (k n) n := Iff.rfl

example (k : ℕ → ℕ) (hk : ∀ n, k n ≤ n) :
    (fun n ↦ (Erdos725.L (k n) n : ℝ)) ~[atTop] fun n ↦ Erdos725Target.answer (k n) n :=
  Erdos725Proof.erdos725_statement k hk

-- the answer for k < n is the closed form Φ(k,n), and for k = n it is Φ(n−1,n)
example (k n : ℕ) (h : k < n) : Erdos725Target.answer k n = Erdos725Target.closedForm k n := by
  simp [Erdos725Target.answer, h]
example (n : ℕ) : Erdos725Target.answer n n = Erdos725Target.closedForm (n - 1) n := by
  simp [Erdos725Target.answer]

#print axioms Erdos725Proof.erdos725_statement
