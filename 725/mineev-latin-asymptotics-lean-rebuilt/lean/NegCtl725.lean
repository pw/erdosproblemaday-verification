import Erdos725Proof
open Filter Asymptotics
-- negative control: a different right-hand side (twice the answer) must be rejected
example (k : ℕ → ℕ) (hk : ∀ n, k n ≤ n) :
    (fun n ↦ (Erdos725.L (k n) n : ℝ)) ~[atTop] fun n ↦ 2 * Erdos725Target.answer (k n) n :=
  Erdos725Proof.erdos725_statement k hk
