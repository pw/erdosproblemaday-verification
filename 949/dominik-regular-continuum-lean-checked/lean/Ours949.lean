import Erdos949Regular

/-! erdos tick 2026-12-02 (ours): the submitted regular-case theorem is stated for any rational vector space,
so inside ℝ it gives good sets of EVERY regular uncountable size up to the continuum, in ZFC terms with no
hypothesis on the continuum: take a ℚ-subspace W of that size. So at a singular continuum the open question is
only whether size 𝔠 itself is reached. -/

open Cardinal

theorem ours_every_regular_size (W : Submodule ℚ ℝ) (hreg : (#W).IsRegular) (hunc : ℵ₀ < #W)
    (S : Set ℝ) (hS : ∀ a ∈ S, ∀ b ∈ S, a + b ∉ S) :
    ∃ A : Set W, #A = #W ∧ (∀ a ∈ A, (a : ℝ) ∉ S) ∧ ∀ a ∈ A, ∀ b ∈ A, ((a : ℝ) + b) ∉ S := by
  classical
  let S' : Set W := {x | (x : ℝ) ∈ S}
  have hS' : Erdos949Regular.SumFree S' := by
    intro a ha b hb hab
    exact hS a ha b hb (by simpa [S'] using hab)
  by_contra hno
  apply Erdos949Regular.no_counterexample S' hS' ?_ hreg hunc
  intro A hA hAA
  by_contra hlt
  apply hno
  refine ⟨A, le_antisymm (Cardinal.mk_set_le A) (not_lt.mp hlt), ?_, ?_⟩
  · intro a ha
    simpa [S'] using hA a ha
  · intro a ha b hb
    simpa [S'] using hAA a ha b hb

#print axioms ours_every_regular_size
