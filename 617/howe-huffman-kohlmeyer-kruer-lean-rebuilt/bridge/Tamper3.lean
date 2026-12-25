import Erdos617
set_option autoImplicit false
namespace T3Bridge617
-- Statement copied verbatim from google-deepmind/formal-conjectures
-- FormalConjectures/ErdosProblems/617.lean, lines 42-46 (identical at fbc51c0 and at main 5f2098d, 23 Dec 2026).
theorem erdos_617 (r : ℕ) (hr : r ≥ 3) {V : Type} [Fintype V] [DecidableEq V]
    (hV : Fintype.card V = r^2 + 1) (coloring : Sym2 V → Fin r) :
    ∃ (S : Finset V) (k : Fin r),
      S.card = r + 2 ∧
      ∀ u ∈ S, ∀ v ∈ S, u ≠ v → coloring s(u, v) ≠ k := by
  exact Erdos617.erdos_617 r hr hV coloring
end T3Bridge617
#print axioms Erdos617.erdos_617
#print axioms T3Bridge617.erdos_617
