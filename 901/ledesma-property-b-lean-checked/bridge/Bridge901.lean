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

theorem fc_lower5 : (37 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 5 3 := bridge_eq 5 3 ▸ Erdos901.lower5
theorem fc_upper5 : FCB.Hypergraph.minChromaticEdges 5 3 ≤ 51 := bridge_eq 5 3 ▸ Erdos901.upper5
theorem fc_lower6 : (70 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 6 3 := bridge_eq 6 3 ▸ Erdos901.lower6
theorem fc_lower7 : (145 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 7 3 := bridge_eq 7 3 ▸ Erdos901.lower7
theorem fc_lower8 : (300 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 8 3 := bridge_eq 8 3 ▸ Erdos901.lower8
theorem fc_lower9 : (620 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 9 3 := bridge_eq 9 3 ▸ Erdos901.lower9
theorem fc_lower10 : (1275 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 10 3 := bridge_eq 10 3 ▸ Erdos901.lower10
theorem fc_lower11 : (2616 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 11 3 := bridge_eq 11 3 ▸ Erdos901.lower11
theorem fc_lower12 : (5361 : ℕ∞) ≤ FCB.Hypergraph.minChromaticEdges 12 3 := bridge_eq 12 3 ▸ Erdos901.lower12

-- fixed-order: Erdos901.fixed uses ¬ colorable 2; check its definition and exact values
example (v r : ℕ) : Erdos901.fixed v r = ⨅ (G : _root_.Finset (_root_.Finset (Fin v))) (_ : FCB.Finset.IsUniform G r)
      (_ : ¬ FCB.Finset.HypergraphColorable G 2), (G.card : ℕ∞) := rfl
theorem fc_fixed11 : Erdos901.fixed 11 5 = 66 := Erdos901.fixed11_exact
theorem fc_fixed12 : Erdos901.fixed 12 5 = 66 := Erdos901.fixed12_exact

#print axioms fc_lower5
#print axioms fc_upper5
#print axioms fc_lower12
#print axioms fc_fixed11
#print axioms fc_fixed12
