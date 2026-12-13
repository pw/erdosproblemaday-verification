import Erdos708
/-!
Bridge (erdosproblemaday.com, 13 Dec 2026): Flanagan's `Erdos708.erdos708` implies the statements
of the two open Formal Conjectures pull requests for Erdős #708.
* FC708a: definitions copied VERBATIM from FC PR #8104 (pathscale, head b914b7e, 708.lean,
  sha256 27d41c1f…): `window`, `HasProductCover`, `HasCoveringSize`, `g`; targets
  `erdos_708` (∀ ε > 0, eventually g n ≤ (2 + ε) n) and `erdos_708.variants.two_n`.
* FC708b: definitions copied VERBATIM from FC PR #4388 (JuanMarchetto, head 9863270):
  `HasCoveringSize`, `IsMinCoveringSize`; targets `erdos_708.parts.i` and `parts.ii`.
Every theorem below is conditional on `Erdos708.RSHyp` (Rosser–Schoenfeld 1962), as is erdos708.
-/
open Filter

namespace FC708a

def window (start length : ℕ) : Finset ℕ := Finset.Icc (start + 1) (start + length)

def HasProductCover (A : Finset ℕ) (start k : ℕ) : Prop :=
  ∃ B : Finset ℕ, B ⊆ window start (A.sup id) ∧ B.card ≤ k ∧
    (∏ a ∈ A, a) ∣ ∏ b ∈ B, b

def HasCoveringSize (n k : ℕ) : Prop :=
  ∀ A : Finset ℕ, A.card = n → (∀ a ∈ A, 2 ≤ a) → ∀ start : ℕ,
    HasProductCover A start k

noncomputable def g (n : ℕ) : ℕ := sInf {k : ℕ | HasCoveringSize n k}

theorem hasCoveringSize_two_mul (h : Erdos708.RSHyp) (n : ℕ) : HasCoveringSize n (2 * n - 1) := by
  intro A hcard htwo start
  obtain ⟨B, hB, hc, hd⟩ := Erdos708.erdos708 h (A.sup id) start A
    (fun a ha => ⟨by have := htwo a ha; omega, Finset.le_sup (f := id) ha⟩)
  exact ⟨B, hB, hcard ▸ hc, hd⟩

theorem erdos_708_variants_two_n (h : Erdos708.RSHyp) : ∀ n : ℕ, g n ≤ 2 * n :=
  fun n => Nat.sInf_le (hasCoveringSize_two_mul h n)

theorem erdos_708 (h : Erdos708.RSHyp) :
    ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop, (g n : ℝ) ≤ (2 + ε) * (n : ℝ) := by
  intro ε hε
  refine Eventually.of_forall (fun n => ?_)
  have h1 : (g n : ℝ) ≤ 2 * (n : ℝ) := by exact_mod_cast erdos_708_variants_two_n h n
  nlinarith [(Nat.cast_nonneg n : (0 : ℝ) ≤ n)]

end FC708a

namespace FC708b

def HasCoveringSize (n k : ℕ) : Prop :=
  ∀ A : Finset ℕ, A.card = n → (∀ a ∈ A, 2 ≤ a) →
    ∀ m : ℕ, 0 < m →
      ∃ B ⊆ Finset.Ico m (m + A.sup id), B.card ≤ k ∧ (∏ a ∈ A, a) ∣ ∏ b ∈ B, b

def IsMinCoveringSize (g : ℕ → ℕ) : Prop :=
  ∀ n, IsLeast {k | HasCoveringSize n k} (g n)

theorem hasCoveringSize_two_mul (h : Erdos708.RSHyp) (n : ℕ) : HasCoveringSize n (2 * n - 1) := by
  intro A hcard htwo m hm
  obtain ⟨B, hB, hc, hd⟩ := Erdos708.erdos708 h (A.sup id) (m - 1) A
    (fun a ha => ⟨by have := htwo a ha; omega, Finset.le_sup (f := id) ha⟩)
  refine ⟨B, fun x hx => ?_, hcard ▸ hc, hd⟩
  have := Finset.mem_Icc.1 (hB hx)
  exact Finset.mem_Ico.2 ⟨by omega, by omega⟩

theorem erdos_708_parts_ii (h : Erdos708.RSHyp) :
    ∀ g : ℕ → ℕ, IsMinCoveringSize g → ∀ n, g n ≤ 2 * n :=
  fun g hg n => (hg n).2 (hasCoveringSize_two_mul h n)

theorem erdos_708_parts_i (h : Erdos708.RSHyp) : ∀ g : ℕ → ℕ, IsMinCoveringSize g →
    ∃ E : ℕ → ℝ, E =o[atTop] (fun _ => (1 : ℝ)) ∧
      ∀ n, (g n : ℝ) ≤ (2 + E n) * n := by
  intro g hg
  refine ⟨fun _ => 0, Asymptotics.isLittleO_zero _ _, fun n => ?_⟩
  have : (g n : ℝ) ≤ 2 * (n : ℝ) := by exact_mod_cast erdos_708_parts_ii h g hg n
  simpa using this

end FC708b

#print axioms FC708a.erdos_708
#print axioms FC708a.erdos_708_variants_two_n
#print axioms FC708b.erdos_708_parts_i
#print axioms FC708b.erdos_708_parts_ii
