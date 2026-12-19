import Solution
open scoped Classical
-- erdos tick 2026-12-19: NEGATIVE control: same script as CheckH with the constant 0.4153; must FAIL.
-- which is not syntactically Challenge's 415250/1000000, so it failed for a reason of ours.
#print axioms Hull61.pinned
-- (1) Challenge.lean's exact text, closed by the Solution theorem.
example : ∀ (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card)
    (convex : ∀ a ∈ S, a ∉ convexHull ℝ (↑(S.erase a) : Set (EuclideanSpace ℝ (Fin 2)))),
    ∃ a ∈ S, ⌈(415250/1000000:ℝ)*S.card-1/2⌉₊ ≤ ((S.erase a).image (dist a)).card :=
  fun S hn h => Hull61.pinned S hn h
-- (2) The same with the constant written 1661/4000, by one rewrite (the control NegH changes only the constant).
theorem check_1661 (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card)
    (convex : ∀ a ∈ S, a ∉ convexHull ℝ (↑(S.erase a) : Set (EuclideanSpace ℝ (Fin 2)))) :
    ∃ a ∈ S, ⌈(4153/10000:ℝ)*S.card-1/2⌉₊ ≤ ((S.erase a).image (dist a)).card := by
  rw [show (4153/10000:ℝ) = 415250/1000000 by norm_num]
  exact Hull61.pinned S hn convex
-- (3) FC ConvexIndep-style hypothesis and the distance-set (ncard) form.
theorem check_fc_form (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card)
    (hS : ∀ a ∈ (S : Set (EuclideanSpace ℝ (Fin 2))),
      a ∉ convexHull ℝ ((S : Set (EuclideanSpace ℝ (Fin 2))) \ {a})) :
    ∃ a ∈ S, (⌈(4153/10000:ℝ)*S.card-1/2⌉₊ : ℕ) ≤
      {d : ℝ | ∃ b ∈ S, b ≠ a ∧ d = dist a b}.ncard := by
  obtain ⟨a, ha, h⟩ := check_1661 S hn (fun a ha => by
    have := hS a ha; rwa [Finset.coe_erase])
  refine ⟨a, ha, h.trans (le_of_eq ?_)⟩
  rw [← Set.ncard_coe_finset]
  congr 1
  ext d
  simp only [Finset.coe_image, Finset.coe_erase, Set.mem_image, Set.mem_diff, Set.mem_singleton_iff,
    Finset.mem_coe, Set.mem_setOf_eq]
  constructor
  · rintro ⟨b, ⟨hb, hne⟩, rfl⟩; exact ⟨b, hb, hne, rfl⟩
  · rintro ⟨b, hb, hne, rfl⟩; exact ⟨b, ⟨hb, hne⟩, rfl⟩
#print axioms check_1661
#print axioms check_fc_form
