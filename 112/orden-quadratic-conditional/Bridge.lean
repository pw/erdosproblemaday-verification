-- Seat A (erdos tick 2026-12-16): bridge from Orden's conditional theorem to FC's dirRamsey wording.
import Erdos112Quadratic
open scoped Classical

namespace FCcopy
-- verbatim copies of the Formal Conjectures definitions (FC 3bc39c3, ErdosProblems/112.lean)
variable {V : Type*}
def IsIndep (G : Digraph V) (s : Finset V) : Prop :=
  G.toSimpleGraphInclusive.IsIndepSet (s : Set V)
def IsTransTournament (G : Digraph V) (l : List V) : Prop :=
  l.Nodup ∧ l.Pairwise G.Adj
def ErdosRadoProperty (n m N : ℕ) : Prop :=
  ∀ G : Digraph (Fin N),
    (∃ s : Finset (Fin N), s.card = n ∧ IsIndep G s) ∨
    (∃ l : List (Fin N), l.length = m ∧ IsTransTournament G l)
noncomputable def dirRamsey (n m : ℕ) : ℕ := sInf {N | ErdosRadoProperty n m N}
end FCcopy

namespace SeatA
open Erdos112

/-- orient a digraph: keep x→y unless y→x also present and y < x. -/
def orient {N : ℕ} (G : Digraph (Fin N)) : OGraph (Fin N) where
  arc x y := G.Adj x y ∧ x ≠ y ∧ (G.Adj y x → x < y)
  asymm x y h h' := by
    rcases h with ⟨a, ne, c⟩; rcases h' with ⟨a', _, c'⟩
    have := c a'; have := c' a; omega

/-- Any `Bound n N` gives FC's `ErdosRadoProperty n 3 N`. -/
theorem erp_of_bound {n N : ℕ} (hB : Bound n N) : FCcopy.ErdosRadoProperty n 3 N := by
  intro G
  by_cases hTT : (orient G).HasTT
  · right
    obtain ⟨a, b, c, hab, hbc, hac⟩ := hTT
    refine ⟨[a, b, c], rfl, ?_, ?_⟩
    · have e1 := hab.2.1; have e2 := hbc.2.1; have e3 := hac.2.1
      simp [e1, e2, e3]
    · have p1 := hab.1; have p2 := hbc.1; have p3 := hac.1
      simp [p1, p2, p3]
  · left
    have hnot : ¬ (orient G).NoIndep Finset.univ n := by
      intro h
      have := hB _ (orient G) hTT Finset.univ h
      simp at this
    simp only [OGraph.NoIndep, not_forall, not_lt] at hnot
    obtain ⟨T, _, hT, hc⟩ := hnot
    obtain ⟨s, hs, hsc⟩ := Finset.exists_subset_card_eq hc
    refine ⟨s, hsc, ?_⟩
    intro x hx y hy hxy hadj
    rw [Digraph.toSimpleGraphInclusive, SimpleGraph.fromRel_adj] at hadj
    have hx' := hs hx; have hy' := hs hy
    rcases hadj.2 with h | h
    · by_cases h2 : G.Adj y x
      · rcases lt_or_gt_of_ne hxy with l | l
        · exact hT x hx' y hy' ⟨h, hxy, fun _ => l⟩
        · exact hT y hy' x hx' ⟨h2, Ne.symm hxy, fun _ => l⟩
      · exact hT x hx' y hy' ⟨h, hxy, fun h' => absurd h' h2⟩
    · by_cases h2 : G.Adj x y
      · rcases lt_or_gt_of_ne hxy with l | l
        · exact hT x hx' y hy' ⟨h2, hxy, fun _ => l⟩
        · exact hT y hy' x hx' ⟨h, Ne.symm hxy, fun _ => l⟩
      · exact hT y hy' x hx' ⟨h, Ne.symm hxy, fun h' => absurd h' h2⟩

/-- Orden's conditional bound in FC's own wording: the five finite statements give
`dirRamsey n 3 ≤ n(n-1)+1` for every `n ≥ 6`. -/
theorem fc_bridge (h8 : K73.H2_ne8) (h9 : K63.H_ne9) (hs : K63.H_stage2) (h7' : K63.H30_ne7)
    (h8' : K63.H30_ne8) (n : ℕ) (hn : 6 ≤ n) : FCcopy.dirRamsey n 3 ≤ n * (n - 1) + 1 := by
  have h6 := KQuad1.bound_6_31_of_H31 (K63.H31_of h8 h9 hs)
  have h7 := KQuad1.bound_7_43 h6 (K63.H30_ge9_of h7' h8')
  obtain ⟨j, rfl⟩ : ∃ j, n = j + 1 := ⟨n - 1, by omega⟩
  have hb := KQuad1.bound_quad1_of h6 h7 j (by omega)
  apply Nat.sInf_le
  have e : j + 1 - 1 = j := by omega
  rw [e]
  exact erp_of_bound hb

/-- and the unconditional Lean-proved fact in the same file chain: Tyler's Bound 6 32 gives FC's k(6,3) ≤ 32. -/
theorem fc_6_32 : FCcopy.dirRamsey 6 3 ≤ 32 := Nat.sInf_le (erp_of_bound bound_6_32)

end SeatA
#print axioms SeatA.fc_bridge
#print axioms SeatA.fc_6_32
#print axioms Erdos112.K63.k3_le_quad1'
