import Erdos1088
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Data.Sym.Card
/-! Seat B bridge (2026-12-20): Formal Conjectures `ErdosProblems/1088.lean` (FC e688457) definitions,
transcribed verbatim (`distanceSet`/`distinctDistances` from FormalConjecturesForMathlib/Geometry/Metric.lean;
FC's `ℝ^d` is `EuclideanSpace ℝ (Fin d)`, FormalConjecturesForMathlib/Geometry/Euclidean.lean:22),
and FC's `erdos_1088` proved word for word from `erdos1088_polynomial`. -/
open Filter Asymptotics
open scoped Classical
namespace FCBridge1088

noncomputable def distanceSet {X : Type*} [MetricSpace X] (points : Finset X) : Finset ℝ :=
  points.offDiag.image fun (pair : X × X) => dist pair.1 pair.2
noncomputable def distinctDistances {X : Type*} [MetricSpace X] (points : Finset X) : ℕ :=
  (distanceSet points).card
def PairwiseDistancesDistinct {d : ℕ} (A : Finset (EuclideanSpace ℝ (Fin d))) : Prop :=
  distinctDistances A = Nat.choose A.card 2
def HasSubsetWithDistinctDistances {d : ℕ} (n : ℕ) (S : Finset (EuclideanSpace ℝ (Fin d))) : Prop :=
  ∃ A : Finset (EuclideanSpace ℝ (Fin d)), A ⊆ S ∧ A.card = n ∧ PairwiseDistancesDistinct A
def cardSet (d n : ℕ) : Set ℕ :=
  { m | n ≤ m ∧ ∀ S : Finset (EuclideanSpace ℝ (Fin d)), S.card = m → HasSubsetWithDistinctDistances n S }
noncomputable def f (d n : ℕ) : ℕ := sInf (cardSet d n)

/-- Squared Euclidean distance as a coordinate sum. -/
theorem dist_sq_eq {d : ℕ} (x y : EuclideanSpace ℝ (Fin d)) :
    dist x y ^ 2 = ∑ i, (x i - y i) ^ 2 := by
  rw [EuclideanSpace.dist_eq, Real.sq_sqrt (by positivity)]
  simp [Real.dist_eq, sq_abs]

/-- All distances distinct on distinct unordered pairs ⇒ FC's `PairwiseDistancesDistinct`. -/
theorem pdd_of_distinct {d : ℕ} {A : Finset (EuclideanSpace ℝ (Fin d))}
    (h : ∀ x ∈ A, ∀ y ∈ A, ∀ u ∈ A, ∀ v ∈ A, x ≠ y → u ≠ v → dist x y = dist u v →
      (x = u ∧ y = v) ∨ (x = v ∧ y = u)) :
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
  have := h x hx y hy u hu v hv hxy huv (by simpa [L] using hL)
  simpa [Sym2.eq_iff] using this

/-- (b) The explicit polynomial bound, for every `d` and every `n ≥ 3`:
`f d n ≤ max n (4 + C(C(n,2),2) · C(d+h−1, h−1))`, `h = n·C(n−1,2)`. -/
theorem f_le_poly (n : ℕ) (hn : 3 ≤ n) (d : ℕ) :
    f d n ≤ max n (4 + (n.choose 2).choose 2 *
      (d + (n * ((n - 1).choose 2) - 1)).choose (n * ((n - 1).choose 2) - 1)) := by
  refine Nat.sInf_le ⟨le_max_left _ _, fun S hS => ?_⟩
  let e := (EuclideanSpace.equiv (Fin d) ℝ).toEquiv
  have hX : 3 + (n.choose 2).choose 2 *
      (d + (n * ((n - 1).choose 2) - 1)).choose (n * ((n - 1).choose 2) - 1) < (S.map e.toEmbedding).card := by
    rw [Finset.card_map, hS]; omega
  obtain ⟨Y, hY, hYc, hYd⟩ := erdos1088_polynomial hn (S.map e.toEmbedding) hX
  refine ⟨Y.map e.symm.toEmbedding, ?_, by rw [Finset.card_map, hYc], ?_⟩
  · intro p hp
    obtain ⟨q, hq, rfl⟩ := Finset.mem_map.mp hp
    obtain ⟨s, hs, rfl⟩ := Finset.mem_map.mp (hY hq)
    simpa using hs
  · apply pdd_of_distinct
    intro x hx y hy u hu v hv hxy huv hdist
    obtain ⟨x', hx', rfl⟩ := Finset.mem_map.mp hx
    obtain ⟨y', hy', rfl⟩ := Finset.mem_map.mp hy
    obtain ⟨u', hu', rfl⟩ := Finset.mem_map.mp hu
    obtain ⟨v', hv', rfl⟩ := Finset.mem_map.mp hv
    have hsq := congrArg (· ^ 2) hdist
    simp only [dist_sq_eq] at hsq
    have key := hYd x' hx' y' hy' (fun h => hxy (by rw [h])) u' hu' v' hv'
      (fun h => huv (by rw [h])) (by simpa [e] using hsq)
    rcases key with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · left; exact ⟨by rw [h1], by rw [h2]⟩
    · right; exact ⟨by rw [h1], by rw [h2]⟩

/-- FC's `erdos_1088`, verbatim statement over the transcribed `f`. -/
theorem erdos_1088 :
    ∀ n ≥ 3, (fun d : ℕ ↦ Real.logb 2 (f d n : ℝ)) =o[atTop] (fun d : ℕ ↦ (d : ℝ)) := by
  intro n hn
  set h0 : ℕ := n * ((n - 1).choose 2) - 1
  set M : ℕ := (n.choose 2).choose 2
  set K : ℝ := (n : ℝ) + 4 + M * ((h0 : ℝ) + 1) ^ h0
  have hK1 : 1 ≤ K := by
    have : (0:ℝ) ≤ M * ((h0 : ℝ) + 1) ^ h0 := by positivity
    have : (0:ℝ) ≤ n := by positivity
    linarith
  set u : ℕ → ℝ := fun d => Real.logb 2 K + h0 * (Real.log d / Real.log 2)
  -- u = o(d)
  have hlog : (fun d : ℕ => Real.log d) =o[atTop] (fun d : ℕ => (d : ℝ)) :=
    Real.isLittleO_log_id_atTop.comp_tendsto tendsto_natCast_atTop_atTop
  have hconst : (fun _ : ℕ => Real.logb 2 K) =o[atTop] (fun d : ℕ => (d : ℝ)) :=
    (isLittleO_const_id_atTop (Real.logb 2 K)).comp_tendsto tendsto_natCast_atTop_atTop
  have hu : u =o[atTop] (fun d : ℕ => (d : ℝ)) := by
    have h2 := hlog.const_mul_left ((h0 : ℝ) / Real.log 2)
    refine hconst.add (h2.congr_left fun d => ?_)
    ring
  refine IsBigO.trans_isLittleO (IsBigO.of_bound 1 ?_) hu
  filter_upwards [eventually_ge_atTop 1] with d hd
  have hdR : (1 : ℝ) ≤ d := by exact_mod_cast hd
  have hu0 : 0 ≤ u d := by
    have : 0 ≤ Real.logb 2 K := Real.logb_nonneg one_lt_two hK1
    have : 0 ≤ Real.log d / Real.log 2 := div_nonneg (Real.log_nonneg hdR) (Real.log_nonneg one_le_two)
    positivity
  rw [Real.norm_eq_abs, Real.norm_eq_abs, one_mul, abs_of_nonneg hu0]
  rcases Nat.eq_zero_or_pos (f d n) with h0f | hpos
  · rw [h0f]; simpa using hu0
  have hf1 : (1 : ℝ) ≤ f d n := by exact_mod_cast hpos
  rw [abs_of_nonneg (Real.logb_nonneg one_lt_two hf1)]
  -- f ≤ B ≤ K d^h0
  have hB : f d n ≤ max n (4 + M * (d + h0).choose h0) := f_le_poly n hn d
  have hch : ((d + h0).choose h0 : ℝ) ≤ ((h0 : ℝ) + 1) ^ h0 * (d : ℝ) ^ h0 := by
    have h1 : (d + h0).choose h0 ≤ (d + h0) ^ h0 := Nat.choose_le_pow _ _
    have h2 : ((d + h0 : ℕ) : ℝ) ≤ ((h0 : ℝ) + 1) * d := by
      push_cast; nlinarith
    calc ((d + h0).choose h0 : ℝ) ≤ ((d + h0 : ℕ) : ℝ) ^ h0 := by exact_mod_cast h1
      _ ≤ (((h0 : ℝ) + 1) * d) ^ h0 := pow_le_pow_left₀ (by positivity) h2 _
      _ = _ := mul_pow _ _ _
  have hdh : (1 : ℝ) ≤ (d : ℝ) ^ h0 := one_le_pow₀ hdR
  have hfK : (f d n : ℝ) ≤ K * (d : ℝ) ^ h0 := by
    have hBR : (f d n : ℝ) ≤ (n : ℝ) + (4 + M * ((d + h0).choose h0 : ℝ)) := by
      have : f d n ≤ n + (4 + M * (d + h0).choose h0) := hB.trans (max_le (by omega) (by omega))
      exact_mod_cast this
    have hM : (0 : ℝ) ≤ M := by positivity
    have : (M : ℝ) * ((d + h0).choose h0 : ℝ) ≤ M * (((h0 : ℝ) + 1) ^ h0 * (d : ℝ) ^ h0) :=
      mul_le_mul_of_nonneg_left hch hM
    have hn0 : (0:ℝ) ≤ n := by positivity
    have : (0:ℝ) ≤ M * ((h0 : ℝ) + 1) ^ h0 := by positivity
    simp only [K]; nlinarith
  calc Real.logb 2 (f d n : ℝ) ≤ Real.logb 2 (K * (d : ℝ) ^ h0) :=
        Real.logb_le_logb_of_le one_lt_two (by linarith) hfK
    _ = u d := by
        simp only [u]
        rw [Real.logb_mul (by linarith) (by positivity), Real.logb_pow]
        simp only [Real.logb]

end FCBridge1088
#print axioms FCBridge1088.erdos_1088
#print axioms FCBridge1088.f_le_poly
#print axioms erdos1088_polynomial
