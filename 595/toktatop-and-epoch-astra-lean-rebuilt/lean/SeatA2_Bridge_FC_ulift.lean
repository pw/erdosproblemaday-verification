import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Data.Fintype.EquivFin
import Erdos595
open SimpleGraph Set
namespace Erdos595
-- verbatim from FC @91804c0 FormalConjectures/ErdosProblems/595.lean
def IsCountableUnionOfTriangleFree {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ H : ℕ → SimpleGraph V, (∀ i, (H i).CliqueFree 3) ∧ G = ⨆ i, H i
end Erdos595
-- my own bridge, independent of the submitter's Official595.lean
universe u
theorem bridge_595 :
    ∃ (V : Type u) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 4 ∧ ¬Erdos595.IsCountableUnionOfTriangleFree G := by
  classical
  obtain ⟨V, E, unc, sym, irr, k4, nc⟩ := _root_.erdos_595
  let U := ULift.{u} V
  refine ⟨U, ⟨fun hfin => ?_⟩, ⟨fun x y => E x.down y.down, ⟨fun x y h => sym _ _ h⟩, ⟨fun x => irr _⟩⟩, ?_, ?_⟩
  · have : Finite V := Finite.of_injective (fun x : V => (ULift.up x : U)) (fun a b h => congrArg ULift.down h)
    have := Fintype.ofFinite V
    exact unc ⟨fun x => (Fintype.equivFin V x).val, fun a b h => (Fintype.equivFin V).injective (Fin.ext h)⟩
  · intro s hs
    let e : Fin 4 ≃ s := (Finset.equivFinOfCardEq hs.card_eq).symm
    refine k4 (fun i => (e i).val.down) (fun i j hij => ?_)
    exact hs.isClique (e i).property (e j).property (fun h => hij (e.injective (Subtype.ext h)))
  · rintro ⟨H, free, cov⟩
    refine nc ⟨fun n x y => (H n).Adj ⟨x⟩ ⟨y⟩, fun n x y z a b c => ?_, fun x y h => ?_⟩
    · exact free n {⟨x⟩, ⟨y⟩, ⟨z⟩} (is3Clique_triple_iff.mpr ⟨a, c, b⟩)
    · have : (⨆ i, H i).Adj ⟨x⟩ ⟨y⟩ := by rw [← cov]; exact h
      exact iSup_adj.mp this
#print axioms bridge_595
