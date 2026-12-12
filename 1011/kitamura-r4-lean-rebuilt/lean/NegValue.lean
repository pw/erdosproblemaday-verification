import Erdos1011R4

/-!
Bridge from K. Kitamura's r = 4 development (KitaKen1/erdos-1011-lean, commit c1a089d)
to the statement used by google-deepmind/formal-conjectures,
FormalConjectures/ErdosProblems/1011.lean (commit 9c07ad1).
The definition below is copied from Formal Conjectures character for character;
the explicit answer is stated in the theorem, not hidden behind an existential.
-/

namespace FCBridge
open SimpleGraph

def thresholds (r n : ℕ) : Set ℕ :=
  {m | ∀ G : SimpleGraph (Fin n),
    m ≤ G.edgeSet.ncard → r ≤ G.chromaticNumber → ¬ G.CliqueFree 3}

theorem fc_r4 (n : ℕ) :
    IsLeast (thresholds 4 n)
      (if n ≤ 10 then 0 else if n = 11 then 21 else (n - 3) ^ 2 / 4 + 6) := by
  obtain ⟨h1, h2⟩ :=
    Erdos1011.isExactThresholdValue_of_f_eq (Erdos1011.verified_fixed_four_all_n n).2
  refine ⟨h1, ?_⟩
  intro m hm
  by_contra hlt
  exact h2 m (Nat.lt_of_not_le hlt) hm

/-- Sanity values, read off the theorem. -/
example : IsLeast (thresholds 4 11) 21 := by simpa using fc_r4 11
example : IsLeast (thresholds 4 15) 43 := by simpa using fc_r4 15  -- NEGATIVE CONTROL: wrong value, must fail
example : IsLeast (thresholds 4 16) 48 := by simpa using fc_r4 16
example : IsLeast (thresholds 4 90) 1898 := by simpa using fc_r4 90

end FCBridge

#print axioms FCBridge.fc_r4
