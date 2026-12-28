import FormalConjectures.ErdosProblems.«99»
import E99Hoop.Final

-- Our own spelled-out reading of the problem, with no FC definitions.
def OurStatement : Prop :=
  ∀ᶠ n : ℕ in Filter.atTop, ∀ A : Finset (EuclideanSpace ℝ (Fin 2)),
    A.card = n →
    ((∀ p ∈ A, ∀ q ∈ A, p ≠ q → 1 ≤ dist p q) ∧ (∃ p ∈ A, ∃ q ∈ A, dist p q = 1)) →
    (∀ B : Finset (EuclideanSpace ℝ (Fin 2)), B.card = n →
       ((∀ p ∈ B, ∀ q ∈ B, p ≠ q → 1 ≤ dist p q) ∧ (∃ p ∈ B, ∃ q ∈ B, dist p q = 1)) →
       Metric.diam (A : Set (EuclideanSpace ℝ (Fin 2))) ≤ Metric.diam (B : Set (EuclideanSpace ℝ (Fin 2)))) →
    ∃ p ∈ A, ∃ q ∈ A, ∃ r ∈ A, dist p q = 1 ∧ dist q r = 1 ∧ dist p r = 1

-- FC's exact statement, by its type
theorem bridge_fc : type_of% @Erdos99.erdos_99 := E99Hoop.erdos_99_final

-- FC's statement implies our spelled-out reading
theorem bridge_ours : OurStatement := by
  have h := bridge_fc
  unfold OurStatement
  filter_upwards [h] with n hn A hc hm hmin
  obtain ⟨p, hp, q, hq, r, hr, h1, h2, h3⟩ := hn A hc ⟨fun p hp q hq hpq => hm.1 p hp q hq hpq, hm.2⟩
    (isMinOn_iff.mpr fun B hB => hmin B hB.1 ⟨hB.2.1, hB.2.2⟩)
  exact ⟨p, hp, q, hq, r, hr, h1, h2, h3⟩

#print axioms E99Hoop.erdos_99_final
#print axioms bridge_fc
#print axioms bridge_ours
#print axioms Erdos99.erdos_99
