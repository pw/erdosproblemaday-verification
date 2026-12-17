import Erdos509
import Sharp

/- Seat D (2026-12-17): Formal Conjectures 509.lean (clone f387342) retyped verbatim in a fresh
   namespace that opens none of the submitter's namespaces, then closed two ways. -/
open Polynomial
open scoped Real

namespace FCRetypeD

section BoundedDiscCover

universe u v

variable {M : Type u} [MetricSpace M]

structure BoundedDiscCover (S : Set M) (r : ℝ) (ι : Type v) where
  (C : ι → M)
  (R : ι → ℝ)
  (h_cover : S ⊆ ⋃ (i : ι), Metric.closedBall (C i) (R i))
  (h_summable : Summable (fun i : ι => R i))
  (h_bdd : ∑' i, R i ≤ r)
  (h_pos : ∀ i, 0 < R i)

end BoundedDiscCover

/-- Route 1: through the submitter's FC-shaped theorem. -/
theorem erdos_509 : ∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type), Nonempty (BoundedDiscCover {z | ‖f.eval z‖ ≤ 1} 2 ι) := by
  intro f hm hn
  obtain ⟨ι, ⟨c⟩⟩ := _root_.Erdos509.erdos_509 f hm hn
  exact ⟨ι, ⟨⟨c.C, c.R, c.h_cover, c.h_summable, c.h_bdd, c.h_pos⟩⟩⟩

/-- Route 2: from the finite cover theorem only, with our own conversion. -/
theorem erdos_509' : ∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type), Nonempty (BoundedDiscCover {z | ‖f.eval z‖ ≤ 1} 2 ι) := by
  intro f hm hn
  obtain ⟨ι, fi, C, R, _hcard, hpos, hsum, hcov⟩ := _root_.Split509.erdos_509_finite f hm hn
  refine ⟨ι, ⟨⟨C, R, ?_, (hasSum_fintype R).summable, by rwa [tsum_fintype], hpos⟩⟩⟩
  intro z hz
  obtain ⟨i, hi⟩ := hcov z (by simpa [_root_.Split509.level] using hz)
  exact Set.mem_iUnion.mpr ⟨i, Metric.mem_closedBall.mpr hi⟩

/-- Finite form spelled out in plain Mathlib terms (at most natDegree disks). -/
theorem erdos_509_finite_plain : ∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type) (_ : Fintype ι) (C : ι → ℂ) (R : ι → ℝ),
      Fintype.card ι ≤ f.natDegree ∧ (∀ i, 0 < R i) ∧ (∑ i, R i) ≤ 2 ∧
      {z | ‖f.eval z‖ ≤ 1} ⊆ ⋃ i, Metric.closedBall (C i) (R i) := by
  intro f hm hn
  obtain ⟨ι, fi, C, R, hcard, hpos, hsum, hcov⟩ := _root_.Split509.erdos_509_finite f hm hn
  refine ⟨ι, fi, C, R, hcard, hpos, hsum, ?_⟩
  intro z hz
  obtain ⟨i, hi⟩ := hcov z (by simpa [_root_.Split509.level] using hz)
  exact Set.mem_iUnion.mpr ⟨i, Metric.mem_closedBall.mpr hi⟩

/-- Consistency/positive control: the FC statement with budget 1.9 is FALSE (from the
    submitter's sharpness theorem), stated in OUR retyped structure. -/
theorem not_19 : ¬ (∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type), Nonempty (BoundedDiscCover {z | ‖f.eval z‖ ≤ 1} 1.9 ι)) := by
  intro h
  obtain ⟨f, hm, hn, hno⟩ := _root_.Erdos509.erdos_509_sharp 1.9 (by norm_num)
  obtain ⟨ι, ⟨c⟩⟩ := h f hm hn
  exact hno ⟨ι, ⟨⟨c.C, c.R, c.h_cover, c.h_summable, c.h_bdd, c.h_pos⟩⟩⟩

end FCRetypeD

#check @FCRetypeD.erdos_509
#check @Split509.erdos_509_finite
#check @Erdos509.erdos_509_sharp
#print Split509.Cover
#print Split509.level
#print Split509.EnergyComparison
#print Split509.BodySplit
#print axioms FCRetypeD.erdos_509
#print axioms FCRetypeD.erdos_509'
#print axioms FCRetypeD.erdos_509_finite_plain
#print axioms FCRetypeD.not_19
#print axioms Split509.erdos_509_finite
#print axioms Erdos509.erdos_509
#print axioms Erdos509.erdos_509_sharp
#print axioms Split509.energyComparison_verified
#print axioms Split509.bodySplit_verified
