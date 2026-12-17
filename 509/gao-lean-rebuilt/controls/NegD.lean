import Erdos509
import Sharp
open Polynomial
namespace NegD
universe u v
variable {M : Type u} [MetricSpace M]
structure BoundedDiscCover (S : Set M) (r : ℝ) (ι : Type v) where
  (C : ι → M)
  (R : ι → ℝ)
  (h_cover : S ⊆ ⋃ (i : ι), Metric.closedBall (C i) (R i))
  (h_summable : Summable (fun i : ι => R i))
  (h_bdd : ∑' i, R i ≤ r)
  (h_pos : ∀ i, 0 < R i)
-- NEG1: budget 2 -> 1.9 must FAIL
theorem neg_budget : ∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type), Nonempty (BoundedDiscCover {z | ‖f.eval z‖ ≤ 1} 1.9 ι) := by
  intro f hm hn
  obtain ⟨ι, ⟨c⟩⟩ := _root_.Erdos509.erdos_509 f hm hn
  exact ⟨ι, ⟨⟨c.C, c.R, c.h_cover, c.h_summable, c.h_bdd, c.h_pos⟩⟩⟩
-- NEG2: n disks -> n-1 disks must FAIL
theorem neg_count (f : ℂ[X]) (hm : f.Monic) (hn : f.natDegree ≠ 0) :
    Split509.Cover (Split509.level f) 2 (f.natDegree - 1) :=
  Split509.erdos_509_finite f hm hn
-- NEG3: closed balls -> open balls must FAIL
theorem neg_open : ∀ (f : ℂ[X]), f.Monic → f.natDegree ≠ 0 →
    ∃ (ι : Type) (C : ι → ℂ) (R : ι → ℝ), {z | ‖f.eval z‖ ≤ 1} ⊆ ⋃ i, Metric.ball (C i) (R i) := by
  intro f hm hn
  obtain ⟨ι, ⟨c⟩⟩ := _root_.Erdos509.erdos_509 f hm hn
  exact ⟨ι, c.C, c.R, c.h_cover⟩
end NegD
