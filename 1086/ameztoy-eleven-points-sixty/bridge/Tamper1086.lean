/- Referee bridge. Formal Conjectures' `triangleAreaCount` and `g` (file ErdosProblems/1086.lean, clone e688457),
   copied verbatim with the two instances and `triangle_area` they use, and `g 11 = 60` proved from the submission. -/
import ExactEleven1086
import Mathlib.Geometry.Euclidean.Angle.Oriented.Affine

scoped[EuclideanGeometry] notation "ℝ²" => EuclideanSpace ℝ (Fin 2)
open scoped EuclideanGeometry Finset

noncomputable instance Module.orientedEuclideanSpaceFinTwo : Module.Oriented ℝ ℝ² (Fin 2) :=
  ⟨Module.Basis.orientation <| PiLp.basisFun 2 _ _⟩

instance fact_finrank_euclideanSpace_fin_two : Fact (Module.finrank ℝ ℝ² = 2) :=
  ⟨finrank_euclideanSpace_fin⟩

namespace EuclideanGeometry
variable {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P] [NormedAddTorsor V P]
variable [Module.Oriented ℝ V (Fin 2)] [Fact (Module.finrank ℝ V = 2)]
noncomputable def triangle_area (a b c : P) : ℝ :=
  Module.Oriented.positiveOrientation.areaForm (a -ᵥ c) (b -ᵥ c) / 2
end EuclideanGeometry

lemma abs_area (a b c : ℝ²) :
    |EuclideanGeometry.triangle_area a b c| =
      Erdos1086.Witness.area (a 0, a 1) (b 0, b 1) (c 0, c 1) := by
  have h : EuclideanGeometry.triangle_area a b c =
      ((a 0 - c 0) * (b 1 - c 1) - (b 0 - c 0) * (a 1 - c 1)) / 2 := by
    rw [EuclideanGeometry.triangle_area, Orientation.areaForm_to_volumeForm,
      Module.Oriented.positiveOrientation.volumeForm_robust (EuclideanSpace.basisFun (Fin 2) ℝ) rfl,
      Module.Basis.det_apply]
    simp [Matrix.det_fin_two, Module.Basis.toMatrix]
  rw [h, Erdos1086.Witness.area, abs_div, abs_two]
  congr 2
  ring

namespace Erdos1086
open Filter

open scoped Classical in
noncomputable def triangleAreaCount (P : Finset ℝ²) (a : ℝ) : ℕ :=
  ((P.powersetCard 3).filter fun T =>
    ∃ p q r : ℝ², T = {p, q, r} ∧ |EuclideanGeometry.triangle_area p q r| = a).card

noncomputable def g (n : ℕ) : ℕ :=
  sSup {m : ℕ | ∃ (P : Finset ℝ²) (a : ℝ), P.card = n ∧ 0 < a ∧ triangleAreaCount P a = m}

noncomputable def pairEquiv : ℝ² ≃ ℝ × ℝ :=
  (WithLp.equiv 2 (Fin 2 → ℝ)).trans (finTwoArrowEquiv ℝ)

lemma pairEquiv_apply (p : ℝ²) : pairEquiv p = (p 0, p 1) := rfl

lemma count_eq (P : Finset ℝ²) (a : ℝ) :
    triangleAreaCount P a = (Witness.triangles a (P.map pairEquiv.toEmbedding)).card := by
  classical
  have : Witness.triangles a (P.map pairEquiv.toEmbedding) =
      ((P.powersetCard 3).filter fun T =>
        ∃ p q r : ℝ², T = {p, q, r} ∧ |EuclideanGeometry.triangle_area p q r| = a).map
        (Finset.mapEmbedding pairEquiv.toEmbedding).toEmbedding := by
    ext U
    simp only [Witness.triangles, Finset.mem_filter, Finset.powersetCard_map, Finset.mem_map]
    constructor
    · rintro ⟨⟨T, hT, rfl⟩, x, y, z, e, ar⟩
      refine ⟨T, ⟨hT, pairEquiv.symm x, pairEquiv.symm y, pairEquiv.symm z, ?_, ?_⟩, rfl⟩
      · apply Finset.map_injective pairEquiv.toEmbedding
        change T.map pairEquiv.toEmbedding = _
        have e' : T.map pairEquiv.toEmbedding = {x, y, z} := e
        rw [e']; simp [Finset.map_insert]
      · rw [abs_area]
        simpa only [← pairEquiv_apply, Equiv.apply_symm_apply] using ar
    · rintro ⟨T, ⟨hT, p, q, r, rfl, ar⟩, rfl⟩
      refine ⟨⟨_, hT, rfl⟩, pairEquiv p, pairEquiv q, pairEquiv r, ?_, ?_⟩
      · change ({p, q, r} : Finset ℝ²).map pairEquiv.toEmbedding = _
        simp [Finset.map_insert]
      · rw [abs_area] at ar; exact ar
  rw [this, Finset.card_map]
  unfold triangleAreaCount
  congr

theorem g_eleven : g 11 = 59 := by
  apply IsGreatest.csSup_eq
  constructor
  · obtain ⟨Q, hQ, ht⟩ := (eleven_exact 1 one_pos).1
    refine ⟨Q.map pairEquiv.symm.toEmbedding, 1, by simpa, one_pos, ?_⟩
    have : (Q.map pairEquiv.symm.toEmbedding).map pairEquiv.toEmbedding = Q := by
      rw [Finset.map_map]
      convert Finset.map_refl (s := Q)
      ext x <;> simp
    rw [count_eq, this, ht]
  · rintro m ⟨P, a, hP, ha, rfl⟩
    rw [count_eq]
    exact eleven_sixty_upper _ (by simpa) a ha

end Erdos1086
#print axioms Erdos1086.g_eleven
