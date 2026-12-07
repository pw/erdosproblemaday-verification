import Mathlib
/-! Bridge: Bruno Marquez Rivera's literal statement (text copied from audit/run-203/PublicationAudit.lean at
bmr3/Erdos580Public 77e1c78) implies the statement proposed in Formal Conjectures PR #7133 (open), restricted to
n ≤ 27. A statement-level check only: it does not import his proof. -/
noncomputable def LiteralVertex580Through27 : Prop := by
  classical
  exact ∀ n : Nat, 1 ≤ n → n ≤ 27 →
    ∀ G : SimpleGraph (Fin n),
      (n+1)/2 ≤ (Finset.univ.filter (fun v : Fin n =>
        (n+1)/2 ≤ (Finset.univ.filter (fun w : Fin n => G.Adj v w)).card)).card →
      ∀ t : Nat, 1 ≤ t → t ≤ n/2 →
        ∀ T : SimpleGraph (Fin t), T.IsTree → T.IsContained G

open scoped Classical in
/-- FC PR #7133's body of `erdos_580`, with `n ≤ 27` added. -/
def FC7133Through27Wrong : Prop :=
  ∀ (n : ℕ), n ≤ 27 → ∀ (G : SimpleGraph (Fin n)),
      n ≤ 2 * (Finset.univ.filter (fun v => n ≤ 2 * G.degree v)).card →
        ∀ m : ℕ, 2 * m ≤ n + 2 → ∀ T : SimpleGraph (Fin m), T.IsTree → T.IsContained G

theorem bridge_wrong (h : LiteralVertex580Through27) : FC7133Through27Wrong := by
  classical
  intro n hn27 G hG m hm T hT
  have hm1 : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h0 | h0
    · subst h0; exact hT.connected.nonempty.elim fun x => x.elim0
    · exact h0
  have hn1 : 1 ≤ n := by omega
  have hdeg : ∀ v : Fin n, (Finset.univ.filter (fun w : Fin n => G.Adj v w)).card = G.degree v := by
    intro v
    rw [← SimpleGraph.card_neighborFinset_eq_degree]
    congr 1; ext w; simp
  have hset : (Finset.univ.filter (fun v : Fin n =>
        (n+1)/2 ≤ (Finset.univ.filter (fun w : Fin n => G.Adj v w)).card)) =
      Finset.univ.filter (fun v => n ≤ 2 * G.degree v) := by
    ext v; simp only [Finset.mem_filter, Finset.mem_univ, true_and, hdeg v]; omega
  exact h n hn1 hn27 G (by rw [hset]; omega) m hm1 (by omega) T hT

#print axioms bridge_wrong
