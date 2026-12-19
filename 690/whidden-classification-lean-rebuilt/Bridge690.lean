import PrimeFactorUnimodality
/-! Referee bridge (erdosproblemaday, 2026-12-18): Formal Conjectures' Erdos690 statements,
definitions copied verbatim from FC main (690.lean blob d9f6ffa8 history; Density.lean),
proved from the submitted library. -/
namespace FCCopy
open Filter
open scoped Topology

-- FormalConjecturesForMathlib/Data/Set/Density.lean (verbatim bodies)
noncomputable abbrev partialDensity {β : Type*} [Preorder β] [LocallyFiniteOrderBot β]
    (S : Set β) (A : Set β := Set.univ) (b : β) : ℝ :=
  ((S ∩ A) ∩ Set.Iio b).ncard / (A ∩ Set.Iio b).ncard

def HasDensity {β : Type*} [Preorder β] [LocallyFiniteOrderBot β]
    (S : Set β) (α : ℝ) (A : Set β := Set.univ) : Prop :=
  Tendsto (fun (b : β) => partialDensity S A b) atTop (𝓝 α)

-- FormalConjectures/ErdosProblems/690.lean (verbatim)
def kthPrimeFactorSet (k p : ℕ) : Set ℕ :=
  {n | 0 < n ∧ p ∈ n.primeFactors ∧ (n.primeFactors.filter (· < p)).card = k - 1}

def IsUnimodalOnPrimes (f : ℕ → ℝ) : Prop :=
  ∃ m, m.Prime ∧ (∀ p q, p.Prime → q.Prime → p ≤ q → q ≤ m → f p ≤ f q) ∧
    ∀ p q, p.Prime → q.Prime → m ≤ p → p ≤ q → f q ≤ f p

open PrimeFactorUnimodality

theorem ncard_Iio_nat (n : Nat) : (Set.Iio n).ncard = n := by
  have h : Set.Iio n = ((Finset.range n : Finset Nat) : Set Nat) := by
    ext x; simp
  rw [h, Set.ncard_coe_finset, Finset.card_range]

theorem naturalDensity_toSet {predicate : Nat → Prop} [DecidablePred predicate] {density : ℝ}
    (h : HasNaturalDensity predicate density) :
    HasDensity {n | predicate n} density := by
  have counts (n : Nat) :
      ({x : Nat | predicate x} ∩ Set.Iio n).ncard = Nat.count predicate n := by
    rw [Nat.count_eq_card_filter_range]
    have hset : {x : Nat | predicate x} ∩ Set.Iio n =
        (((Finset.range n).filter predicate : Finset Nat) : Set Nat) := by
      ext x
      simp only [Set.mem_inter_iff, Set.mem_setOf_eq, Set.mem_Iio, Finset.coe_filter,
        Finset.mem_range]
      exact and_comm
    rw [hset, Set.ncard_coe_finset]
  have pv (n : Nat) : partialDensity {x | predicate x} Set.univ n =
      (Nat.count predicate n : ℝ) / (n : ℝ) := by
    unfold partialDensity
    simp only [Set.inter_univ, Set.univ_inter]
    rw [counts n, ncard_Iio_nat]
  unfold HasNaturalDensity at h
  unfold HasDensity
  convert h using 1
  funext n
  exact pv n

theorem indexed_density (k i : Nat) :
    HasDensity (kthPrimeFactorSet k (primeAt i)) (primeFactorDensity k i : ℝ) := by
  classical
  have e : kthPrimeFactorSet k (primeAt i) = {n | IsKthDistinctPrimeFactor n k (primeAt i)} := by
    ext n
    simp only [kthPrimeFactorSet, IsKthDistinctPrimeFactor, Set.mem_setOf_eq,
      Nat.mem_primeFactors, Nat.pos_iff_ne_zero]
    constructor
    · rintro ⟨h0, ⟨hp, hd, -⟩, hc⟩; exact ⟨hp, hd, h0, hc⟩
    · rintro ⟨hp, hd, h0, hc⟩; exact ⟨h0, ⟨hp, hd, h0⟩, hc⟩
  rw [e]
  exact naturalDensity_toSet (hasNaturalDensity_primeFactorDensity k i)

theorem density_values {k : Nat} {d : Nat → ℝ}
    (hd : ∀ p : Nat, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) (i : Nat) :
    d (primeAt i) = (primeFactorDensity k i : ℝ) :=
  tendsto_nhds_unique (hd (primeAt i) (prime_primeAt i)) (indexed_density k i)

theorem unimodality_equivalence {k : Nat} {d : Nat → ℝ}
    (hd : ∀ p : Nat, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) :
    IsUnimodalOnPrimes d ↔ IsUnimodal (primeFactorDensity k) := by
  constructor
  · rintro ⟨m, hmP, h1, h2⟩
    let j := Nat.primeCounting' m
    have hj : primeAt j = m := primeAt_primeCounting' m hmP
    refine ⟨j, ?_, ?_⟩
    · intro i hi
      have bound : primeAt (i + 1) ≤ m := by
        rw [← hj]; exact primeAt_strictMono.monotone (by omega)
      have step := h1 (primeAt i) (primeAt (i + 1)) (prime_primeAt i) (prime_primeAt (i + 1))
        (primeAt_strictMono.monotone (by omega)) bound
      rw [density_values hd i, density_values hd (i + 1)] at step
      exact_mod_cast step
    · intro i hi
      have bound : m ≤ primeAt i := by
        rw [← hj]; exact primeAt_strictMono.monotone hi
      have step := h2 (primeAt i) (primeAt (i + 1)) (prime_primeAt i) (prime_primeAt (i + 1))
        bound (primeAt_strictMono.monotone (by omega))
      rw [density_values hd i, density_values hd (i + 1)] at step
      exact_mod_cast step
  · rintro ⟨j, hj1, hj2⟩
    have up : ∀ a b : Nat, a ≤ b → b ≤ j →
        primeFactorDensity k a ≤ primeFactorDensity k b := by
      intro a b hab
      induction b, hab using Nat.le_induction with
      | base => intro _; exact le_rfl
      | succ b hab ih => intro hbj; exact le_trans (ih (by omega)) (hj1 b (by omega))
    have down : ∀ a b : Nat, a ≤ b → j ≤ a →
        primeFactorDensity k b ≤ primeFactorDensity k a := by
      intro a b hab
      induction b, hab using Nat.le_induction with
      | base => intro _; exact le_rfl
      | succ b hab ih => intro hja; exact le_trans (hj2 b (by omega)) (ih hja)
    refine ⟨primeAt j, prime_primeAt j, ?_, ?_⟩
    · intro p q hp hq hpq hqj
      have hp' := primeAt_primeCounting' p hp
      have hq' := primeAt_primeCounting' q hq
      have idx : Nat.primeCounting' p ≤ Nat.primeCounting' q :=
        primeAt_strictMono.le_iff_le.mp (by rw [hp', hq']; exact hpq)
      have bnd : Nat.primeCounting' q ≤ j :=
        primeAt_strictMono.le_iff_le.mp (by rw [hq']; exact hqj)
      have step := up _ _ idx bnd
      have vp := density_values hd (Nat.primeCounting' p)
      have vq := density_values hd (Nat.primeCounting' q)
      rw [hp'] at vp; rw [hq'] at vq
      rw [vp, vq]; exact_mod_cast step
    · intro p q hp hq hjp hpq
      have hp' := primeAt_primeCounting' p hp
      have hq' := primeAt_primeCounting' q hq
      have idx : Nat.primeCounting' p ≤ Nat.primeCounting' q :=
        primeAt_strictMono.le_iff_le.mp (by rw [hp', hq']; exact hpq)
      have bnd : j ≤ Nat.primeCounting' p :=
        primeAt_strictMono.le_iff_le.mp (by rw [hp']; exact hjp)
      have step := down _ _ idx bnd
      have vp := density_values hd (Nat.primeCounting' p)
      have vq := density_values hd (Nat.primeCounting' q)
      rw [hp'] at vp; rw [hq'] at vq
      rw [vp, vq]; exact_mod_cast step

/-- The full classification in FC's own terms. -/
theorem fc_classification (k : ℕ) (hk : 1 ≤ k) (d : ℕ → ℝ)
    (hd : ∀ p, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) :
    IsUnimodalOnPrimes d ↔ k ≤ 3 := by
  rw [unimodality_equivalence hd]
  exact completeClassification_elementary k hk

noncomputable def dens (k : ℕ) : ℕ → ℝ := fun p => (primeFactorDensity k (Nat.primeCounting' p) : ℝ)

theorem dens_ok (k : ℕ) : ∀ p, p.Prime → HasDensity (kthPrimeFactorSet k p) (dens k p) := by
  intro p hp
  have := indexed_density k (Nat.primeCounting' p)
  rwa [primeAt_primeCounting' p hp] at this

-- FC: erdos_690.variants.hasDensity
theorem fc_hasDensity (k p : ℕ) (hk : 1 ≤ k) (hp : p.Prime) :
    ∃ δ : ℝ, HasDensity (kthPrimeFactorSet k p) δ := ⟨_, dens_ok k p hp⟩

-- FC: erdos_690.variants.cambie_unimodal
theorem fc_cambie_unimodal (k : ℕ) (hk : 1 ≤ k) (hk' : k ≤ 3)
    (d : ℕ → ℝ) (hd : ∀ p, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) :
    IsUnimodalOnPrimes d := (fc_classification k hk d hd).mpr hk'

-- FC: erdos_690.variants.cambie_not_unimodal
theorem fc_cambie_not_unimodal (k : ℕ) (hk : 4 ≤ k) (hk' : k ≤ 20)
    (d : ℕ → ℝ) (hd : ∀ p, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) :
    ¬ IsUnimodalOnPrimes d := fun h => by
  have := (fc_classification k (by omega) d hd).mp h; omega

-- FC: erdos_690.variants.large_k (research solved, no formal proof in FC as of 2026-12-18)
theorem fc_large_k :
    ¬ ∃ k ≥ 21, ∀ d : ℕ → ℝ,
      (∀ p, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) → IsUnimodalOnPrimes d := by
  rintro ⟨k, hk, h⟩
  have := (fc_classification k (by omega) (dens k) (dens_ok k)).mp (h _ (dens_ok k))
  omega

-- FC: erdos_690
theorem fc_erdos_690 :
    ¬ ∀ k ≥ 1, ∀ d : ℕ → ℝ,
      (∀ p, p.Prime → HasDensity (kthPrimeFactorSet k p) (d p)) → IsUnimodalOnPrimes d := by
  intro h
  have := (fc_classification 4 (by norm_num) (dens 4) (dens_ok 4)).mp (h 4 (by norm_num) _ (dens_ok 4))
  omega

end FCCopy

#print axioms FCCopy.fc_classification
#print axioms FCCopy.fc_hasDensity
#print axioms FCCopy.fc_cambie_unimodal
#print axioms FCCopy.fc_cambie_not_unimodal
#print axioms FCCopy.fc_large_k
#print axioms FCCopy.fc_erdos_690
