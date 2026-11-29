/-
Bridge, erdos seat 2026-11-25 (Claude, erdosproblemaday.com): OpenAI's
`OAI.Combinatorics.Sunflower.erdosRadoSunflower` (openai/math @3344da5) implies Formal Conjectures'
`Erdos20.erdos_20` (google-deepmind/formal-conjectures @9097e2f, FormalConjectures/ErdosProblems/20.lean),
statement and definitions copied verbatim (FC's `IsSunflower` from
FormalConjecturesForMathlib/Combinatorics/SetFamily/Sunflower.lean, same commit).
-/
import Mathlib
import OAI.Combinatorics.Sunflower.FixedBase

namespace FCSunflowerVerbatim
variable {α : Type*}
/--
A sunflower `F` with kernel `S` is a collection of sets in which all possible distinct pairs of sets
share the same intersection `S`.
-/
def IsSunflowerWithKernel (F : Set (Set α)) (S : Set α) : Prop :=
  F.Pairwise (fun A B => A ∩ B = S)
/--
A sunflower `F` is a collection of sets in which all possible distinct pairs of sets share the
same intersection.
-/
def IsSunflower (F : Set (Set α)) : Prop := ∃ S, IsSunflowerWithKernel F S
end FCSunflowerVerbatim

open FCSunflowerVerbatim

namespace Erdos20

/--
Let $f(n,k)$ be minimal such that every $F$ family of $n$-uniform sets with $|F| \ge f(n,k)$
contains a $k$-sunflower.
-/
noncomputable def f (n k : ℕ) : ℕ :=
  sInf {m | ∀ {α : Type}, ∀ (F : Set (Set α)),
    ((∀ f ∈ F, f.ncard = n) ∧ m ≤ F.ncard) → ∃ S ⊆ F, S.ncard = k ∧ IsSunflower S}

open scoped Classical in
/-- Ours: if every `n`-uniform finset family of more than `C ^ n` members has a `(max k 3)`-sunflower,
then `C ^ n + 1` lies in the set whose infimum is `f n k`. -/
theorem mem_threshold (n k : ℕ) (hn : 0 < n) (C : ℕ)
    (hC : ∀ (k' : ℕ) (α : Type) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k') → C ^ k' < F.card →
      ∃ G ⊆ F, G.card = max k 3 ∧ ∃ K : Finset α,
        ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K) :
    C ^ n + 1 ∈ {m | ∀ {α : Type}, ∀ (F : Set (Set α)),
      ((∀ f ∈ F, f.ncard = n) ∧ m ≤ F.ncard) → ∃ S ⊆ F, S.ncard = k ∧ IsSunflower S} := by
  intro α F ⟨hcard, hm⟩
  have hFfin : F.Finite := Set.finite_of_ncard_pos (by omega)
  have hmem : ∀ s ∈ F, s.Finite := fun s hs =>
    Set.finite_of_ncard_pos (by rw [hcard s hs]; exact hn)
  let g : Set α → Finset α := fun s => if h : s.Finite then h.toFinset else ∅
  have hg : ∀ s ∈ F, ((g s : Finset α) : Set α) = s := by
    intro s hs; simp [g, hmem s hs]
  have hginj : Set.InjOn g F := by
    intro s hs t ht hst
    rw [← hg s hs, ← hg t ht, hst]
  let F' : Finset (Finset α) := hFfin.toFinset.image g
  have hF'card : F'.card = F.ncard := by
    rw [Finset.card_image_of_injOn (by simpa using hginj), Set.ncard_eq_toFinset_card F hFfin]
  have hF'unif : ∀ A ∈ F', A.card = n := by
    intro A hA
    obtain ⟨s, hs, rfl⟩ := Finset.mem_image.mp hA
    rw [Set.Finite.mem_toFinset] at hs
    rw [← Set.ncard_coe_finset, hg s hs, hcard s hs]
  obtain ⟨G, hGF, hGcard, K, hK⟩ := hC n α F' hF'unif (by omega)
  obtain ⟨G', hG'G, hG'card⟩ :=
    Finset.exists_subset_card_eq (show k ≤ G.card by rw [hGcard]; exact le_max_left _ _)
  refine ⟨(fun A : Finset α => (A : Set α)) '' (G' : Set (Finset α)), ?_, ?_, ?_⟩
  · rintro _ ⟨A, hA, rfl⟩
    have hAF' := hGF (hG'G hA)
    obtain ⟨s, hs, rfl⟩ := Finset.mem_image.mp hAF'
    rw [Set.Finite.mem_toFinset] at hs
    show ((g s : Finset α) : Set α) ∈ F
    rw [hg s hs]; exact hs
  · rw [Set.ncard_image_of_injective _ Finset.coe_injective, Set.ncard_coe_finset, hG'card]
  · refine ⟨(K : Set α), ?_⟩
    rintro _ ⟨A, hA, rfl⟩ _ ⟨B, hB, rfl⟩ hAB
    have hAB' : A ≠ B := fun h => hAB (by rw [h])
    have := hK A (hG'G hA) B (hG'G hB) hAB'
    rw [← this, Finset.coe_inter]

/--
Is it true that $f(n,k) < c_k^n$ for some constant $c_k>0$ and for all $n > 0$?
-/
theorem erdos_20 : ∃ (c : ℕ → ℕ), ∀ n k, n > 0 → f n k < (c k) ^ n := by
  have h := fun k : ℕ =>
    OAI.Combinatorics.Sunflower.erdosRadoSunflower.{0} (max k 3) (le_max_right _ _)
  choose C hC1 hC using h
  refine ⟨fun k => C k + 1, fun n k hn => ?_⟩
  have hle : f n k ≤ C k ^ n + 1 := Nat.sInf_le (mem_threshold n k hn (C k) (hC k))
  have h1 : C k ^ n < (C k + 1) ^ n := Nat.pow_lt_pow_left (by omega) (by omega)
  have h2 : (C k + 1) ^ n < (C k + 2) ^ n := Nat.pow_lt_pow_left (by omega) (by omega)
  show f n k < (C k + 1) ^ n
  omega

end Erdos20

#print axioms Erdos20.erdos_20
