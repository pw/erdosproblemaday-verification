module

public import Mathlib

@[expose] public section

/-!
# Erdős Problem 1173

Erdős and Hajnal asked: assume GCH, and let `f` be a set mapping on `ω_{ω+1}` with
`|f(α)| ≤ ℵ_ω` for all `α` and `|f(α) ∩ f(β)| < ℵ_ω` for all `α ≠ β`. Does `f` have a free set of
cardinality `ℵ_{ω+1}`?

The answer is no. `Erdos1173.under_GCH` states that under GCH some such `f` has no free set of
cardinality `ℵ_{ω+1}`. The definitions `Cardinal.GCH`, `Erdos1173.IsSetMapping` and
`Erdos1173.IsFreeSet` are those of google-deepmind/formal-conjectures
(`FormalConjecturesForMathlib/SetTheory/Cardinal/ContinuumHypothesis.lean` and
`FormalConjectures/ErdosProblems/1173.lean`).
-/

open Cardinal Ordinal

namespace Cardinal

/-- The **Generalized Continuum Hypothesis**: for every ordinal `o`,
$2^{\aleph_o} = \aleph_{o+1}$. -/
def GCH : Prop := ∀ o : Ordinal.{0}, (2 : Cardinal.{0}) ^ ℵ_ o = ℵ_ (Order.succ o)

end Cardinal

namespace Erdos1173

/-- The **set mapping condition** for `f : ω_{ω+1} → 𝒫(ω_{ω+1})`:
self-avoidance (`α ∉ f α`), image bound (`#(f α) ≤ ℵ_ω`), and almost-disjoint
images (`#(f α ∩ f β) < ℵ_ω` for `α ≠ β`). -/
def IsSetMapping (f : (ω_ (ω + 1)).ToType → Set (ω_ (ω + 1)).ToType) : Prop :=
  (∀ α : (ω_ (ω + 1)).ToType, α ∉ f α) ∧
  (∀ α : (ω_ (ω + 1)).ToType, #(f α) ≤ ℵ_ ω) ∧
  (∀ α β : (ω_ (ω + 1)).ToType, α ≠ β → #(f α ∩ f β : Set (ω_ (ω + 1)).ToType) < ℵ_ ω)

/-- A set `Y ⊆ ω_{ω+1}` is **free** for `f` if for all distinct `α, β ∈ Y`,
`β ∉ f α`. -/
def IsFreeSet (f : (ω_ (ω + 1)).ToType → Set (ω_ (ω + 1)).ToType)
    (Y : Set (ω_ (ω + 1)).ToType) : Prop :=
  ∀ α ∈ Y, ∀ β ∈ Y, α ≠ β → β ∉ f α

/-- **Erdős Problem 1173, negative answer.** Assume GCH. Then there is a set mapping `f` on
`ω_{ω+1}` with `#(f α) ≤ ℵ_ω` and `#(f α ∩ f β) < ℵ_ω` for `α ≠ β` that has no free set of
cardinality `ℵ_{ω+1}`. -/
theorem under_GCH (hGCH : GCH) :
    ¬ ∀ f : (ω_ (ω + 1)).ToType → Set (ω_ (ω + 1)).ToType,
      IsSetMapping f → ∃ Y : Set (ω_ (ω + 1)).ToType, IsFreeSet f Y ∧ #Y = ℵ_ (ω + 1) := by
  sorry

end Erdos1173
