import Full
import Explicit
/- NEGATIVE CONTROL: must FAIL. Claims the explicit theorem already at r + 1 ≥ 2^10. -/
theorem tampered (r : ℕ) (hr : 2^10 ≤ r + 1) : ∀ (n : ℕ) (H : Finset (Finset (Fin n))),
    H.IsUniform r → ∃ D : Finset (Finset (Fin n)),
      H.IsCompleteHypergraphDecomposition r D ∧
        D.card ≤ Hypergraph.cliqueExtremalNumber n r (r + 1) :=
  SuperSauer.LogGain.erdos_719_explicit r hr
