import ExactRange
import Mathlib.Data.PNat.Basic
/-! Seat S bridge (20 Dec 2026): FC 635 definitions copied verbatim from
FormalConjectures/ErdosProblems/635.lean (fc e688457), then tied to Thresholds.closed_form. -/
namespace Erdos635
open Finset
def IsAdmissible (t : ℕ) (A : Finset ℕ) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, t ≤ b - a → ¬ (b - a) ∣ b
open scoped Classical in
noncomputable def maxCard (t N : ℕ) : ℕ :=
  ((Finset.Icc 1 N).powerset.filter (IsAdmissible t)).sup Finset.card

theorem maxCard_eq (t N : ℕ) : maxCard t N = Thresholds.maxCard t N := by
  unfold maxCard Thresholds.maxCard IsAdmissible Thresholds.Admissible
  congr

/-- FC's own objects: the exact value of `maxCard t N` for `0 ≤ N < 6t`, as in erdos_635.parts.i restricted. -/
theorem fc_closed_form (t : ℕ+) (N : ℕ) (h : N < 6 * (t : ℕ)) :
    (fun (t : ℕ+) (N : ℕ) ↦ maxCard t N) t N = Thresholds.closedForm t N := by
  simp only [maxCard_eq]
  exact Thresholds.closed_form t.pos h

example : maxCard 90 512 = 363 := by
  rw [maxCard_eq, Thresholds.closed_form (by decide) (by decide)]; decide

#print axioms maxCard_eq
#print axioms fc_closed_form
end Erdos635
