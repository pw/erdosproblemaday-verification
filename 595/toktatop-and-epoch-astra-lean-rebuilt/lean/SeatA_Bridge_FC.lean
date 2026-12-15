import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Data.Fintype.EquivFin
import Official595

open SimpleGraph Set

namespace SeatAFC

-- verbatim from formal-conjectures 91804c0, FormalConjectures/ErdosProblems/595.lean
def IsCountableUnionOfTriangleFree {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ H : ℕ → SimpleGraph V, (∀ i, (H i).CliqueFree 3) ∧ G = ⨆ i, H i

-- verbatim statement of `erdos_595`; proof term = the submitter's theorem
theorem erdos_595 :
    ∃ (V : Type*) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 4 ∧ ¬IsCountableUnionOfTriangleFree G := by
  exact Erdos595.erdos_595

-- second route, independent of Official595's translation: from the Init-only theorem directly
universe v
theorem erdos_595_direct : ∃ (V : Type v) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 4 ∧ ¬IsCountableUnionOfTriangleFree G := by
  classical
  obtain ⟨V, E, unc, sym, irr, k4, noCover⟩ := _root_.erdos_595
  let G : SimpleGraph (ULift.{v} V) :=
    { Adj := fun x y => E x.down y.down
      symm := ⟨fun x y h => sym _ _ h⟩
      loopless := ⟨fun x => irr _⟩ }
  refine ⟨ULift.{v} V, ?_, G, ?_, ?_⟩
  · rw [← not_finite_iff_infinite]
    intro hf
    have : Finite V := Finite.of_injective (fun x : V => ULift.up.{v} x) (fun a b h => congrArg ULift.down h)
    obtain ⟨n, ⟨e⟩⟩ := Finite.exists_equiv_fin V
    exact unc ⟨fun x => (e x).val, fun a b h => e.injective (Fin.ext h)⟩
  · intro s hs
    let e := (Finset.equivFinOfCardEq hs.card_eq).symm
    apply k4 (fun i => (e i).val.down)
    intro i j hij
    exact hs.isClique (e i).property (e j).property (fun h => hij (e.injective (Subtype.ext h)))
  · rintro ⟨H, free, cov⟩
    apply noCover
    refine ⟨fun n x y => (H n).Adj ⟨x⟩ ⟨y⟩, ?_, ?_⟩
    · intro n x y z xy yz xz
      exact free n {ULift.up x, ULift.up y, ULift.up z} (is3Clique_triple_iff.mpr ⟨xy, xz, yz⟩)
    · intro x y h
      have adj : G.Adj ⟨x⟩ ⟨y⟩ := h
      rw [cov] at adj
      exact iSup_adj.mp adj

end SeatAFC

set_option pp.universes true in
#check @SeatAFC.erdos_595
#print axioms SeatAFC.erdos_595
#print axioms SeatAFC.erdos_595_direct
#print axioms Erdos595.erdos_595
#print axioms erdos595_theorem_one
