import Erdos901
/-! Bridge (referee seat L, 2026-12-20): FC's definitions copied VERBATIM from
formal-conjectures e688457 FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean
into namespace `FCB`, then FC's statements proved from the package's theorems. -/
namespace FCB
namespace Finset
open _root_.Finset
variable {V : Type*} [DecidableEq V]
def IsUniform (H : Finset (Finset V)) (r : ℕ) : Prop := ∀ e ∈ H, e.card = r
def IsProperHypergraphColoring (H : Finset (Finset V)) {C : Type*} (c : V → C) : Prop :=
  ∀ e ∈ H, ∃ x ∈ e, ∃ y ∈ e, c x ≠ c y
def HypergraphColorable (H : Finset (Finset V)) (k : ℕ) : Prop :=
  ∃ c : V → Fin k, FCB.Finset.IsProperHypergraphColoring H c
def HasHypergraphChromaticNumber (H : Finset (Finset V)) (k : ℕ) : Prop :=
  FCB.Finset.HypergraphColorable H k ∧ ∀ j < k, ¬ FCB.Finset.HypergraphColorable H j
end Finset
namespace Hypergraph
noncomputable def minChromaticEdges (r k : ℕ) : ℕ∞ :=
  ⨅ (n : ℕ) (H : Finset (Finset (Fin n))) (_ : FCB.Finset.IsUniform H r)
    (_ : FCB.Finset.HasHypergraphChromaticNumber H k), (H.card : ℕ∞)
end Hypergraph
end FCB

-- the FC predicates agree with the package's, definitionally
theorem bridge_eq (r k : ℕ) : FCB.Hypergraph.minChromaticEdges r k = _root_.Hypergraph.minChromaticEdges r k := rfl
theorem fc_lower5_tampered : (38 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 5 3 := bridge_eq 5 3 ▸ Erdos901.lower5
theorem fc_upper5_tampered : FCB.Hypergraph.minChromaticEdges 5 3 ≤ 50 := bridge_eq 5 3 ▸ Erdos901.upper5
