import Solution
import EPAD173
set_option autoImplicit false
open Affine
open scoped Congruent EuclideanGeometry

namespace FCcopy
local notation "ℝ²" => EuclideanSpace ℝ (Fin 2)

/--
The colouring `c` contains a monochromatic triangle congruent to `T`.

Since `T'` is arbitrary, relabellings and reflections of `T` are allowed. Rescaling is not.
-/
def HasMonochromaticCopy (c : ℝ² → Fin 2) (T : Triangle ℝ ℝ²) : Prop :=
  ∃ T' : Triangle ℝ ℝ², (T'.points ≅ T.points) ∧ ∃ i, ∀ j, c (T'.points j) = i

theorem def_eq : @HasMonochromaticCopy = @Erdos173.HasMonochromaticCopy := rfl

theorem erdos_173 : ∀ (c : ℝ² → Fin 2) (T₁ T₂ : Triangle ℝ ℝ²),
    ¬ HasMonochromaticCopy c T₁ → ¬ HasMonochromaticCopy c T₂ →
      ∃ σ : Equiv.Perm (Fin 3), T₁.points ∘ σ ≅ T₂.points :=
  Erdos173.erdos_173

theorem erdos_173.variants.right_triangle (c : ℝ² → Fin 2) (T : Triangle ℝ ℝ²)
    (hT : ∠ (T.points 0) (T.points 1) (T.points 2) = Real.pi / 2) :
    HasMonochromaticCopy c T :=
  Erdos173.erdos_173.variants.right_triangle c T hT

theorem erdos_173.variants.equilateral_exception : ∃ (c : ℝ² → Fin 2) (T : Triangle ℝ ℝ²),
    dist (T.points 0) (T.points 1) = dist (T.points 1) (T.points 2) ∧
    dist (T.points 1) (T.points 2) = dist (T.points 2) (T.points 0) ∧
    ¬ HasMonochromaticCopy c T :=
  Erdos173.erdos_173.variants.equilateral_exception

/-- Same theorem 1, derived through the submitter's `main` and `board_iff`. -/
theorem via_adapter : ∀ (c : ℝ² → Fin 2) (T₁ T₂ : Triangle ℝ ℝ²),
    ¬ HasMonochromaticCopy c T₁ → ¬ HasMonochromaticCopy c T₂ →
      ∃ σ : Equiv.Perm (Fin 3), T₁.points ∘ σ ≅ T₂.points :=
  fun c => (EPAD173.board_iff c).mp (EPAD173.main c)

/-- Control: the statement with no exception at all is refutable. -/
theorem no_exception_false : ¬ ∀ (c : ℝ² → Fin 2) (T : Triangle ℝ ℝ²), HasMonochromaticCopy c T := by
  intro h
  obtain ⟨c, T, _, _, hn⟩ := Erdos173.erdos_173.variants.equilateral_exception
  exact hn (h c T)

end FCcopy
#print axioms FCcopy.def_eq
#print axioms FCcopy.erdos_173
#print axioms FCcopy.erdos_173.variants.right_triangle
#print axioms FCcopy.erdos_173.variants.equilateral_exception
#print axioms FCcopy.via_adapter
#print axioms FCcopy.no_exception_false
#print axioms EPAD173.main
#print axioms EPAD173.classification
#print axioms EPAD173.sharp
