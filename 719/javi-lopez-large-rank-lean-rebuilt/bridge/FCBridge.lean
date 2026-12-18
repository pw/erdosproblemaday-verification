import Full
import Explicit

/- Referee bridge (erdosproblemaday, 2026-12-18). FC's definitions copied VERBATIM from
   google-deepmind/formal-conjectures FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean
   (last changed 83397bad31, 2026-10-07) into a fresh namespace, so the bridge does not
   rely on the submitter's copy in Statement.lean. -/
namespace RefFC
variable {V : Type*} [DecidableEq V]
def IsUniform (H : Finset (Finset V)) (r : ℕ) : Prop := ∀ e ∈ H, e.card = r
def ContainsCompleteHypergraph (H : Finset (Finset V)) (r k : ℕ) : Prop :=
  ∃ S : Finset V, S.card = k ∧ S.powersetCard r ⊆ H
def IsCompleteHypergraphDecomposition (H : Finset (Finset V)) (r : ℕ)
    (D : Finset (Finset V)) : Prop :=
  (∀ S ∈ D, S.card = r ∨ S.card = r + 1) ∧
    H = D.biUnion (fun S ↦ S.powersetCard r) ∧
    (D : Set (Finset V)).Pairwise fun S T ↦ Disjoint (S.powersetCard r) (T.powersetCard r)
open scoped Classical in
noncomputable def extremalNumber (n r : ℕ) (P : Finset (Finset (Fin n)) → Prop) : ℕ :=
  (((Finset.univ : Finset (Fin n)).powersetCard r).powerset.filter P).sup Finset.card
noncomputable def cliqueExtremalNumber (n r k : ℕ) : ℕ :=
  extremalNumber n r fun H ↦ ¬ ContainsCompleteHypergraph H r k

/-- FC `Erdos719.erdos_719` body, specialised to one rank `r` (FC quantifies ∀ r ≥ 2). -/
def FC719At (r : ℕ) : Prop :=
  ∀ (n : ℕ) (H : Finset (Finset (Fin n))),
    IsUniform H r → ∃ D : Finset (Finset (Fin n)),
      IsCompleteHypergraphDecomposition H r D ∧
        D.card ≤ cliqueExtremalNumber n r (r + 1)

/-- Every FC instance with r + 1 ≥ 2^1024 (all n). -/
theorem fc719_explicit (r : ℕ) (hr : 2^1024 ≤ r + 1) : FC719At r :=
  SuperSauer.LogGain.erdos_719_explicit r hr

/-- FC's statement for all sufficiently large r (all n). -/
theorem fc719_large : ∃ r₀ : ℕ, ∀ r : ℕ, r₀ ≤ r → FC719At r :=
  SuperSauer.erdos_719_large_rank

end RefFC

#print axioms RefFC.fc719_explicit
#print axioms RefFC.fc719_large
