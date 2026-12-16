import Erdos112Quadratic
open scoped Classical
open Erdos112
-- NEG1: H30 weakened to min degree 8 (L = 240): the base-case inequality 384 < 240 + 120 is false.
example (h6 : Bound 6 31)
    (hE : ∀ (V : Type) (D : OGraph V), ¬ D.HasTT → ∀ X : Finset V, D.NoIndep X (5 + 1) →
      X.card = 30 → 240 ≤ D.E X X) : Bound 7 43 := by
  have h := KQuad.step_core (n := 5) (m := 30) (L := 240) (by simpa using h6) hE (by norm_num)
  simpa using h
-- NEG2: claim one less (n(n-1)) from the same hypotheses.
example (h31 : KQuad1.H31) (h30 : KQuad1.H30_ge9) (n : ℕ) (hn : 6 ≤ n) :
    k3 n ≤ n * (n - 1) :=
  KQuad1.k3_le_quad1 h31 h30 n hn
-- NEG3: the improvement-by-two step at j = 3 (n = 4) must fail.
example : Bound 6 31 → Bound 7 43 → True := fun _ _ => trivial
example (hA : Bound 4 13) (hB : Bound 5 21) : Bound 6 31 := KQuad1.step1 (j := 3) (by omega) hA hB
-- POS control: the same file elaborates a true statement.
example (h31 : KQuad1.H31) (h30 : KQuad1.H30_ge9) : k3 8 ≤ 57 := by
  simpa using KQuad1.k3_le_quad1 h31 h30 8 (by omega)
