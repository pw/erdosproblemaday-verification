import Solution
open scoped Classical
-- NEGATIVE CONTROL: constant raised to 0.42; must FAIL to typecheck.
example : ∀ (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card)
    (convex : ∀ a ∈ S, a ∉ convexHull ℝ (↑(S.erase a) : Set (EuclideanSpace ℝ (Fin 2)))),
    ∃ a ∈ S, ⌈(42/100:ℝ)*S.card-1/2⌉₊ ≤ ((S.erase a).image (dist a)).card :=
  fun S hn h => Hull59.pinned S hn h
-- NEGATIVE CONTROL 2: drop the convexity hypothesis (supply `trivial`-style junk); must FAIL.
example : ∀ (S : Finset (EuclideanSpace ℝ (Fin 2))) (hn : 3 ≤ S.card),
    ∃ a ∈ S, ⌈(41508/100000:ℝ)*S.card-1/2⌉₊ ≤ ((S.erase a).image (dist a)).card :=
  fun S hn => Hull59.pinned S hn (fun a ha => by simp)
