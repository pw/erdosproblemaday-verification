import Graph1170
/-! Seat B bridge (2026-12-20): Formal Conjectures PR #4215 (head bb8ed2f, updated 2026-12-19, OPEN, not on FC main e688457),
`FormalConjectures/ErdosProblems/1170.lean`: `OrdinalRamsey` / `OrdinalDiagonalRamsey` transcribed verbatim, and the
negation of the right-hand side of FC's `erdos_1170` proved from DotCSV's `Erdos1170.graph_negative_expanded1170`.
So FC's `erdos_1170` holds with `answer(False)`. -/
open Cardinal Ordinal
namespace FCBridge1170
universe u

def OrdinalRamsey (α β γ : Ordinal.{u}) : Prop :=
  ∀ red blue : SimpleGraph α.ToType, IsCompl red blue →
    (∃ s, red.IsClique s ∧ typeLT s = β) ∨
    (∃ s, blue.IsClique s ∧ typeLT s = γ)

abbrev OrdinalDiagonalRamsey (α β : Ordinal.{u}) : Prop :=
  OrdinalRamsey α β β

theorem not_simultaneous :
    ¬ ∀ α : Ordinal.{0}, α < ω_ 2 → OrdinalDiagonalRamsey (ω_ 2) α :=
  Erdos1170.graph_negative_expanded1170

/-- FC PR #4215's `erdos_1170` with `answer(sorry)` filled by `False`. -/
theorem erdos_1170 :
    False ↔ ∀ α : Ordinal.{0}, α < ω_ 2 → OrdinalDiagonalRamsey (ω_ 2) α :=
  ⟨False.elim, not_simultaneous⟩

end FCBridge1170
#print axioms FCBridge1170.erdos_1170
#print axioms FCBridge1170.not_simultaneous
