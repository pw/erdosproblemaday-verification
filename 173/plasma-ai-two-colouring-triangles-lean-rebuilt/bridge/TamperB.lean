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
def HasMonochromaticCopy (c : ℝ² → Fin 3) (T : Triangle ℝ ℝ²) : Prop :=
  ∃ T' : Triangle ℝ ℝ², (T'.points ≅ T.points) ∧ ∃ i, ∀ j, c (T'.points j) = i

theorem erdos_173 : ∀ (c : ℝ² → Fin 3) (T₁ T₂ : Triangle ℝ ℝ²),
    ¬ HasMonochromaticCopy c T₁ → ¬ HasMonochromaticCopy c T₂ →
      ∃ σ : Equiv.Perm (Fin 3), T₁.points ∘ σ ≅ T₂.points :=
  Erdos173.erdos_173
end FCcopy
