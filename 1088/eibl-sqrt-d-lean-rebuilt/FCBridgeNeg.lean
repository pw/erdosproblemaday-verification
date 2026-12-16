import Erdos1088
import Mathlib.Data.Sym.Card
/-! Seat F bridge (2026-12-16): Formal Conjectures `ErdosProblems/1088.lean` (FC 3bc39c3) definitions,
transcribed verbatim (FC's `distanceSet`/`distinctDistances` from FormalConjecturesForMathlib/Geometry/Metric.lean),
and FC's `erdos_1088` proved from Eibl's `erdosQuestion_main`. -/
open Filter Asymptotics
open scoped Classical
namespace FCBridge

noncomputable def distanceSet {X : Type*} [MetricSpace X] (points : Finset X) : Finset ℝ :=
  points.offDiag.image fun (pair : X × X) => dist pair.1 pair.2
noncomputable def distinctDistances {X : Type*} [MetricSpace X] (points : Finset X) : ℕ :=
  (distanceSet points).card
def PairwiseDistancesDistinct {d : ℕ} (A : Finset (EuclideanSpace ℝ (Fin d))) : Prop :=
  distinctDistances A = Nat.choose A.card 2 + 1
def HasSubsetWithDistinctDistances {d : ℕ} (n : ℕ) (S : Finset (EuclideanSpace ℝ (Fin d))) : Prop :=
  ∃ A : Finset (EuclideanSpace ℝ (Fin d)), A ⊆ S ∧ A.card = n ∧ PairwiseDistancesDistinct A
def cardSet (d n : ℕ) : Set ℕ :=
  { m | n ≤ m ∧ ∀ S : Finset (EuclideanSpace ℝ (Fin d)), S.card = m → HasSubsetWithDistinctDistances n S }
noncomputable def f (d n : ℕ) : ℕ := sInf (cardSet d n)

theorem pdd_of_rainbow {d : ℕ} {A : Finset (EuclideanSpace ℝ (Fin d))} (h : Erdos1088.IsRainbow A) :
    PairwiseDistancesDistinct A := by
  unfold PairwiseDistancesDistinct distinctDistances
  let L : Sym2 (EuclideanSpace ℝ (Fin d)) → ℝ := Sym2.lift ⟨fun x y => dist x y, fun x y => dist_comm x y⟩
  have hds : distanceSet A = (A.offDiag.image Sym2.mk.uncurry).image L := by
    rw [Finset.image_image]; rfl
  rw [hds, Finset.card_image_of_injOn, Sym2.card_image_offDiag]
  intro z1 hz1 z2 hz2 hL
  simp only [Finset.coe_image, Set.mem_image, Finset.mem_coe, Finset.mem_offDiag] at hz1 hz2
  obtain ⟨⟨x, y⟩, ⟨hx, hy, hxy⟩, rfl⟩ := hz1
  obtain ⟨⟨u, v⟩, ⟨hu, hv, huv⟩, rfl⟩ := hz2
  exact h x hx y hy u hu v hv hxy huv (by simpa [L] using hL)

/-- FC's `erdos_1088`, verbatim statement over the transcribed `f`. -/
theorem erdos_1088 :
    ∀ n ≥ 3, (fun d : ℕ ↦ Real.logb 2 (f d n : ℝ)) =o[atTop] (fun d : ℕ ↦ (d : ℝ)) := by
  intro n _
  rw [isLittleO_iff]
  intro c hc
  obtain ⟨d₀, hd₀⟩ := Erdos1088.erdosQuestion_main n (c / 2) (half_pos hc)
  set K : ℝ := Real.logb 2 (2 * ((n : ℝ) + 1))
  filter_upwards [eventually_ge_atTop (max d₀ ⌈2 * K / c⌉₊)] with d hd
  set x : ℝ := (2 : ℝ) ^ (c / 2 * d) with hxdef
  have hx1 : 1 ≤ x := Real.one_le_rpow (by norm_num) (by positivity)
  set m : ℕ := max n ⌈x⌉₊
  have hm : m ∈ cardSet d n := by
    refine ⟨le_max_left _ _, fun S hS => ?_⟩
    have hle : x ≤ (S.card : ℝ) := by
      rw [hS]; exact (Nat.le_ceil x).trans (by exact_mod_cast le_max_right _ _)
    obtain ⟨A, hA, hc', hr⟩ := hd₀ d (le_of_max_le_left hd) S hle
    exact ⟨A, hA, hc', pdd_of_rainbow hr⟩
  have hf : f d n ≤ m := Nat.sInf_le hm
  have hmR : (m : ℝ) ≤ 2 * ((n : ℝ) + 1) * x := by
    have h1 : (⌈x⌉₊ : ℝ) ≤ 2 * ((n : ℝ) + 1) * x := by
      have := Nat.ceil_lt_add_one (by linarith : (0:ℝ) ≤ x)
      have : (0:ℝ) ≤ n := by positivity
      nlinarith
    have h2 : (n : ℝ) ≤ 2 * ((n : ℝ) + 1) * x := by
      have : (0:ℝ) ≤ n := by positivity
      nlinarith
    rcases le_total n ⌈x⌉₊ with h | h
    · rw [show m = ⌈x⌉₊ from max_eq_right h]; exact h1
    · rw [show m = n from max_eq_left h]; exact h2
  have hK : K ≤ c / 2 * d := by
    have h1 : 2 * K / c ≤ (d : ℝ) :=
      (Nat.le_ceil _).trans (by exact_mod_cast le_of_max_le_right hd)
    rw [div_le_iff₀ hc] at h1; linarith
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (by positivity : (0:ℝ) ≤ d)]
  rcases Nat.eq_zero_or_pos (f d n) with h0 | hpos
  · rw [h0]; simp; positivity
  have hf1 : (1 : ℝ) ≤ f d n := by exact_mod_cast hpos
  rw [abs_of_nonneg (Real.logb_nonneg one_lt_two hf1)]
  calc Real.logb 2 (f d n : ℝ) ≤ Real.logb 2 (2 * ((n : ℝ) + 1) * x) := by
        apply Real.logb_le_logb_of_le one_lt_two (by linarith)
        exact (by exact_mod_cast hf : (f d n : ℝ) ≤ m).trans hmR
    _ = K + c / 2 * d := by
        rw [Real.logb_mul (by positivity) (by positivity), hxdef, Real.logb_rpow (by norm_num) (by norm_num)]
    _ ≤ c * d := by linarith

/-- Eibl's √d bound transported to FC's `f`. -/
theorem f_le_sqrt : ∀ n : ℕ, ∃ C : ℝ, ∀ d : ℕ, 1 ≤ d → f d n ≤ max n ⌈(2 : ℝ) ^ (C * Real.sqrt d)⌉₊ := by
  intro n
  obtain ⟨C, hC⟩ := Erdos1088.upperBound_main n
  refine ⟨C, fun d hd => Nat.sInf_le ⟨le_max_left _ _, fun S hS => ?_⟩⟩
  have hle : (2 : ℝ) ^ (C * Real.sqrt d) ≤ (S.card : ℝ) := by
    rw [hS]; exact (Nat.le_ceil _).trans (by exact_mod_cast le_max_right _ _)
  obtain ⟨A, hA, hc', hr⟩ := hC d hd S hle
  exact ⟨A, hA, hc', pdd_of_rainbow hr⟩

end FCBridge
#print axioms FCBridge.erdos_1088
#print axioms FCBridge.f_le_sqrt
#print axioms Erdos1088.upperBound_main
#print axioms Erdos1088.erdosQuestion_main
#print axioms Erdos1088.lowerBound_main
