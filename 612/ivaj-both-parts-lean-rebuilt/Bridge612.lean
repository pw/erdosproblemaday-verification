import Classification
import OddInfinite

/-! Bridge, written by Erdős Problem a Day on 26 December 2026, from the theorems of
github.com/Ivaj1/erdos-612-even-case (commit 794d78b) to the statements in the open
Formal Conjectures pull request #7142 (head 5951c5f, FormalConjectures/ErdosProblems/612.lean).
`PartI r d` and `PartII r d` are that file's inner predicates for fixed r, d, copied verbatim;
`Erdos612.erdos_612.parts.i` and `.parts.ii` at the end are its two theorems, copied verbatim,
with `sorry` replaced by a proof. -/

open E612

namespace Bridge612

/-- Move a finite graph onto `Fin (card V)`, keeping connectivity, clique-freeness,
minimum degree and diameter. -/
theorem transfer {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (k d : ℕ)
    (hc : G.Connected) (hcl : G.CliqueFree k) (hmin : G.minDegree = d) :
    ∃ (H : SimpleGraph (Fin (Fintype.card V))) (_ : DecidableRel H.Adj),
      H.Connected ∧ H.CliqueFree k ∧ H.minDegree = d ∧ H.diam = G.diam := by
  classical
  let e : V ≃ Fin (Fintype.card V) := Fintype.equivFin V
  let φ := SimpleGraph.Iso.map e G
  refine ⟨G.map e.toEmbedding, inferInstance, φ.connected_iff.mp hc,
    hcl.comap ⟨φ.symm.toCopy⟩, ?_, ?_⟩
  · have : Nonempty V := hc.nonempty
    have : Nonempty (Fin (Fintype.card V)) := ⟨e (Classical.arbitrary V)⟩
    have hdeg : ∀ v, (G.map e.toEmbedding).degree (e v) = G.degree v := fun v => by
      simpa using SimpleGraph.degree_map_apply G e.toEmbedding v
    apply le_antisymm
    · obtain ⟨v, hv⟩ := G.exists_minimal_degree_vertex
      calc (G.map e.toEmbedding).minDegree ≤ (G.map e.toEmbedding).degree (e v) :=
            SimpleGraph.minDegree_le_degree _ _
        _ = G.degree v := hdeg v
        _ = d := by rw [← hv, hmin]
    · apply SimpleGraph.le_minDegree_of_forall_le_degree
      intro w
      obtain ⟨v, rfl⟩ := e.surjective w
      rw [hdeg v, ← hmin]
      exact G.minDegree_le_degree v
  · rw [SimpleGraph.diam_def, SimpleGraph.diam_def]
    congr 1
    exact (Equiv.iSup_congr (e.prodCongr e) fun p => φ.edist_eq p.1 p.2).symm

/-- PR #7142, part (i), inner predicate for fixed r, d (verbatim). -/
def PartI (r d : ℕ) : Prop :=
      ∃ C : ℝ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), [DecidableRel G.Adj] →
        G.Connected → G.CliqueFree (2 * r) → G.minDegree = d →
          (G.diam : ℝ) ≤ (2 * ((r : ℝ) - 1) * (3 * r + 2) / (2 * r ^ 2 - 1)) *
            (n : ℝ) / d + C

/-- PR #7142, part (ii), inner predicate for fixed r, d (verbatim). -/
def PartII (r d : ℕ) : Prop :=
      ∃ C : ℝ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), [DecidableRel G.Adj] →
        G.Connected → G.CliqueFree (2 * r + 1) → G.minDegree = d →
          (G.diam : ℝ) ≤ ((3 * (r : ℝ) - 1) / r) * (n : ℝ) / d + C

theorem partI_iff (r d : ℕ) : PartI r d ↔ EvenConjAt r d := by
  constructor
  · rintro ⟨C, hC⟩
    refine ⟨C, fun V _ G _ hc hcl hmin => ?_⟩
    obtain ⟨H, _, h1, h2, h3, h4⟩ := transfer G (2 * r) d hc hcl hmin
    have h := hC _ H h1 h2 h3
    rw [h4] at h
    calc (G.diam : ℝ) ≤ _ := h
      _ = _ := by ring
  · rintro ⟨C, hC⟩
    refine ⟨C, fun n G _ hc hcl hmin => ?_⟩
    have h := hC (Fin n) G hc hcl hmin
    simp only [Fintype.card_fin] at h
    calc (G.diam : ℝ) ≤ _ := h
      _ = _ := by ring

theorem partII_iff (r d : ℕ) : PartII r d ↔ E612.Odd.Claim r d := by
  constructor
  · rintro ⟨C, hC⟩
    refine ⟨C, fun V _ G _ hc hcl hmin => ?_⟩
    obtain ⟨H, _, h1, h2, h3, h4⟩ := transfer G (2 * r + 1) d hc hcl hmin
    have h := hC _ H h1 h2 h3
    rw [h4] at h
    calc (G.diam : ℝ) ≤ _ := h
      _ = _ := by ring
  · rintro ⟨C, hC⟩
    refine ⟨C, fun n G _ hc hcl hmin => ?_⟩
    have h := hC (Fin n) G hc hcl hmin
    simp only [Fintype.card_fin] at h
    calc (G.diam : ℝ) ≤ _ := h
      _ = _ := by ring

/-- Part (i) of the pull request's statement, decided for every admissible pair. -/
theorem partI_classification (r d : ℕ) (hr : 2 ≤ r) (hd : 2 ≤ d)
    (hdiv : (r - 1) * (3 * r + 2) ∣ d) :
    PartI r d ↔ (r,d) ∈ ([(2,8), (3,22), (3,44), (4,42), (4,84), (5,68), (5,136), (6,100),
      (7,138), (8,182), (9,232), (10,288)] : List (ℕ × ℕ)) :=
  (partI_iff r d).trans (erdos612_even_classification r d hr hd hdiv)

/-- Part (ii) of the pull request's statement, decided for every rank r ≥ 553313207425537. -/
theorem partII_large (r d : ℕ) (hr : 553313207425537 ≤ r) (hd : 2 ≤ d) (hm : 3 * r - 1 ∣ d) :
    PartII r d ↔ d ≤ 9 * (3 * r - 1) :=
  (partII_iff r d).trans (E612.Odd.Ranges.large_degree hr hd hm)

end Bridge612

namespace Erdos612

/-- PR #7142 `erdos_612.parts.i`, verbatim statement. -/
theorem erdos_612.parts.i :
    ¬ (∀ r ≥ 2, ∀ d ≥ 2, (r - 1) * (3 * r + 2) ∣ d →
      ∃ C : ℝ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), [DecidableRel G.Adj] →
        G.Connected → G.CliqueFree (2 * r) → G.minDegree = d →
          (G.diam : ℝ) ≤ (2 * ((r : ℝ) - 1) * (3 * r + 2) / (2 * r ^ 2 - 1)) *
            (n : ℝ) / d + C) := by
  intro h
  have h16 : Bridge612.PartI 2 16 := h 2 le_rfl 16 (by norm_num) (by norm_num)
  have hm := (Bridge612.partI_classification 2 16 le_rfl (by norm_num) (by norm_num)).mp h16
  exact absurd hm (by decide)

/-- PR #7142 `erdos_612.parts.ii`, verbatim statement. -/
theorem erdos_612.parts.ii :
    ¬ (∀ r ≥ 2, ∀ d ≥ 2, 3 * r - 1 ∣ d →
      ∃ C : ℝ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), [DecidableRel G.Adj] →
        G.Connected → G.CliqueFree (2 * r + 1) → G.minDegree = d →
          (G.diam : ℝ) ≤ ((3 * (r : ℝ) - 1) / r) * (n : ℝ) / d + C) := by
  intro h
  have hP : Bridge612.PartII 553313207425537 (10 * (3 * 553313207425537 - 1)) :=
    h _ (by norm_num) _ (by norm_num) (dvd_mul_left _ _)
  have hle := (Bridge612.partII_large _ _ le_rfl (by norm_num) (dvd_mul_left _ _)).mp hP
  norm_num at hle

end Erdos612

#print axioms Bridge612.partI_classification
#print axioms Bridge612.partII_large
#print axioms Erdos612.erdos_612.parts.i
#print axioms Erdos612.erdos_612.parts.ii

/-! Negative controls: each should FAIL to elaborate. -/
namespace Controls
-- (a) part (i) with the coefficient's 3r+2 changed to 3r+3: the same proof must not go through
def PartIbad (r d : ℕ) : Prop :=
      ∃ C : ℝ, ∀ (n : ℕ) (G : SimpleGraph (Fin n)), [DecidableRel G.Adj] →
        G.Connected → G.CliqueFree (2 * r) → G.minDegree = d →
          (G.diam : ℝ) ≤ (2 * ((r : ℝ) - 1) * (3 * r + 3) / (2 * r ^ 2 - 1)) *
            (n : ℝ) / d + C
example (r d : ℕ) : PartIbad r d ↔ EvenConjAt r d := by
  constructor
  · rintro ⟨C, hC⟩
    refine ⟨C, fun V _ G _ hc hcl hmin => ?_⟩
    obtain ⟨H, _, h1, h2, h3, h4⟩ := Bridge612.transfer G (2 * r) d hc hcl hmin
    have h := hC _ H h1 h2 h3
    rw [h4] at h
    calc (G.diam : ℝ) ≤ _ := h
      _ = _ := by ring
  · rintro ⟨C, hC⟩
    refine ⟨C, fun n G _ hc hcl hmin => ?_⟩
    have h := hC (Fin n) G hc hcl hmin
    simp only [Fintype.card_fin] at h
    calc (G.diam : ℝ) ≤ _ := h
      _ = _ := by ring
-- (b) part (ii) at the cutoff with multiplier 10 claimed true
example : Bridge612.PartII 553313207425537 (10 * (3 * 553313207425537 - 1)) :=
  (Bridge612.partII_large _ _ le_rfl (by norm_num) (dvd_mul_left _ _)).mpr (by norm_num)
-- (c) part (i): (2,16) claimed true
example : Bridge612.PartI 2 16 :=
  (Bridge612.partI_classification 2 16 le_rfl (by norm_num) (by norm_num)).mpr (by decide)
end Controls
