import Solution
open scoped Classical

#print axioms Pinned41508.realBound
#print axioms Hull59.pinned

-- Statement check: Challenge.lean's text of Hull59.pinned, restated, closed by the Solution theorem.
example : ∀ (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card)
    (convex : ∀ a ∈ S, a ∉ convexHull ℝ (↑(S.erase a) : Set (EuclideanSpace ℝ (Fin 2)))),
    ∃ a ∈ S, ⌈(41508/100000:ℝ)*S.card-1/2⌉₊ ≤ ((S.erase a).image (dist a)).card :=
  fun S hn h => Hull59.pinned S hn h

-- Bridge to Formal Conjectures' ConvexIndep form (a ∉ convexHull (S \ {a})) and its distance-set form.
example (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card)
    (hS : ∀ a ∈ (S : Set (EuclideanSpace ℝ (Fin 2))),
      a ∉ convexHull ℝ ((S : Set (EuclideanSpace ℝ (Fin 2))) \ {a})) :
    ∃ a ∈ S, (⌈(41508/100000:ℝ)*S.card-1/2⌉₊ : ℕ) ≤
      {d : ℝ | ∃ b ∈ S, b ≠ a ∧ d = dist a b}.ncard := by
  obtain ⟨a, ha, h⟩ := Hull59.pinned S hn (fun a ha => by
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
