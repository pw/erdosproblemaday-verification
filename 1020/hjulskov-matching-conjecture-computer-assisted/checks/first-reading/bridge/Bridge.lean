import Erdos1020General.DyadStatement

/-! Referee bridge: the statement written out in raw Finset terms, under the verifier premise. -/

open Erdos1020 Erdos1020.Dyad

/-- "no k pairwise disjoint members" -/
abbrev NoM {n : ℕ} (k : ℕ) (H : Finset (Finset (Fin n))) : Prop :=
  ¬ ∃ M ⊆ H, M.card = k ∧ (M : Set (Finset (Fin n))).Pairwise Disjoint

/-- The submitter's claimed range: k ≥ 2, r ≥ 1, n ≥ k r, for every family. -/
theorem raw_claim {w : Domains.Region → Spot → ByteArray} (ok : verify w = true)
    (n r k : ℕ) (hr : 1 ≤ r) (hk : 2 ≤ k) (hn : k * r ≤ n)
    (H : Finset (Finset (Fin n))) (hU : ∀ e ∈ H, e.card = r) (hM : NoM k H) :
    H.card ≤ max ((k * r - 1).choose r) (n.choose r - (n - k + 1).choose r) := by
  classical
  have h := Erdos1020.Dyad.erdos_1020 ok r k hr hk n (by rw [Nat.mul_comm]; omega)
  have le : H.card ≤ f n r k := by
    unfold f Hypergraph.extremalNumber
    refine Finset.le_sup (f := Finset.card) ?_
    simp only [Finset.mem_filter, Finset.mem_powerset]
    exact ⟨fun e he => Finset.mem_powersetCard.mpr ⟨Finset.subset_univ _, hU e he⟩, hM⟩
  rw [h, emcBound, Nat.mul_comm r k] at le
  exact le

/-- Formal Conjectures' theorem 1020 (r ≥ 3, k > 0, n ≥ r k - 1), with f unfolded. -/
theorem raw_fc {w : Domains.Region → Spot → ByteArray} (ok : verify w = true)
    (r : ℕ) (hr : 3 ≤ r) (n k : ℕ) (hk : 0 < k) (hrk : r * k - 1 ≤ n) :
    open scoped Classical in
    (((Finset.univ : Finset (Fin n)).powersetCard r).powerset.filter (fun H => NoM k H)).sup Finset.card
      = max ((r * k - 1).choose r) (n.choose r - (n - k + 1).choose r) := by
  have h := Erdos1020.Dyad.full ok r hr n k hk hrk
  unfold f Hypergraph.extremalNumber at h
  convert h
  exact Iff.rfl

#print axioms raw_claim
#print axioms raw_fc
