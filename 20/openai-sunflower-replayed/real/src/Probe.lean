import OAI.Combinatorics.Sunflower.FixedBase
import Erdos535Lynn
import Bridge20

open scoped Classical

universe u

/-- The challenge file's statement (ComparatorChallenges/Sunflower.lean, openai/math @3344da5), verbatim,
under a new name, proved by citing OpenAI's theorem: a kernel-level statement match. -/
theorem challenge_statement_holds (r : ℕ) (hr : 3 ≤ r) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type u) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α,
        ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K :=
  OAI.Combinatorics.Sunflower.erdosRadoSunflower r hr

#print axioms OAI.Combinatorics.Sunflower.erdosRadoSunflower
#print axioms challenge_statement_holds
#print axioms Erdos20.erdos_20
#print axioms Erdos535.erdos_535
