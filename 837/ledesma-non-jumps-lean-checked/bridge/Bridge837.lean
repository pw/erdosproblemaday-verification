import Erdos837
/-! Bridge (referee seat L, 2026-12-20): FC definitions copied verbatim from formal-conjectures
e688457 (Hypergraph/Finite.lean IsUniform + hypergraphInduce, Hypergraph/Extremal.lean edgeDensity +
HasDensityJump) into namespace FCB (dot notation replaced by explicit FCB names), then FC's
erdos_837 set and the four main claims stated in FC terms. -/
namespace FCB
open Filter
namespace Finset
variable {V : Type*} [DecidableEq V]
def IsUniform (H : _root_.Finset (_root_.Finset V)) (r : ℕ) : Prop := ∀ e ∈ H, e.card = r
def hypergraphInduce (H : _root_.Finset (_root_.Finset V)) (S : _root_.Finset V) : _root_.Finset (_root_.Finset V) :=
  H.filter (· ⊆ S)
end Finset
namespace Hypergraph
noncomputable def edgeDensity {n : ℕ} (r : ℕ) (H : _root_.Finset (_root_.Finset (Fin n))) : ℝ :=
  (H.card : ℝ) / n.choose r
def HasDensityJump (r : ℕ) (α β : ℝ) (strict : Bool) : Prop :=
  ∀ (v : ℕ → ℕ), Tendsto v atTop atTop →
    ∀ G : (n : ℕ) → _root_.Finset (_root_.Finset (Fin (v n))),
      (∀ n, FCB.Finset.IsUniform (G n) r) →
      (if strict then α < atTop.liminf (fun n ↦ FCB.Hypergraph.edgeDensity r (G n))
        else α ≤ atTop.liminf (fun n ↦ FCB.Hypergraph.edgeDensity r (G n))) →
      ∃ S : (n : ℕ) → _root_.Finset (Fin (v n)),
        Tendsto (fun n ↦ (S n).card) atTop atTop ∧
        β < atTop.liminf (fun n ↦ (FCB.Finset.hypergraphInduce (G n) (S n)).card /
          ((S n).card.choose r : ℝ))
end Hypergraph
/-- The left side of FC's `erdos_837`. -/
def A3 : Set ℝ := {α : ℝ | α ∈ Set.Icc 0 1 ∧ ∃ β : ℝ, α < β ∧
    FCB.Hypergraph.HasDensityJump 3 α β true ∧ ¬ FCB.Hypergraph.HasDensityJump 3 α β false}
end FCB

theorem bridgeJ (r : ℕ) (a b : ℝ) (s : Bool) :
    FCB.Hypergraph.HasDensityJump r a b s ↔ Hypergraph.HasDensityJump r a b s := Iff.rfl

theorem fc_nonjump_of {α : ℝ} (h : ∀ β > α, ¬ Hypergraph.HasDensityJump 3 α β true) : α ∉ FCB.A3 :=
  fun ⟨_, β, hb, hj, _⟩ => h β hb ((bridgeJ 3 α β true).mp hj)

theorem fc_split : ∃ α : ℝ, 0.24041767916534952185943923 < α ∧ α < 0.24041767916534952185943924 ∧
    α ∉ FCB.A3 ∧ ∀ β > α, ¬ FCB.Hypergraph.HasDensityJump 3 α β true := by
  obtain ⟨α, h1, h2, h3⟩ := Erdos837.split_edge_nonjump
  exact ⟨α, h1, h2, fc_nonjump_of h3, h3⟩

theorem fc_twin : ∃ α : ℝ, 0.24258044662013306103908441 < α ∧ α < 0.24258044662013306103908442 ∧
    α ∉ FCB.A3 := by
  obtain ⟨α, h1, h2, h3⟩ := Erdos837.twin_split_nonjump
  exact ⟨α, h1, h2, fc_nonjump_of h3⟩

theorem fc_infinite : {α : ℝ | 0.24258567 < α ∧ α < 0.24258579 ∧
      ∀ β > α, ¬ FCB.Hypergraph.HasDensityJump 3 α β true}.Infinite := Erdos837.infinitely_many_nonjumps



#print axioms fc_split
#print axioms fc_twin
#print axioms fc_infinite
#print axioms Erdos837.main_theorem
#print axioms Erdos837.boundary_reduction
