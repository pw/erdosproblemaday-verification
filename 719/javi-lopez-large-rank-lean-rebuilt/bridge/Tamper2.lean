import Full
import Explicit
/- NEGATIVE CONTROL 2: must FAIL. Wrong bound direction (ex - 1). -/
theorem tampered2 (r : ℕ) (hr : 2^1024 ≤ r + 1) : ∀ (n : ℕ) (H : Finset (Finset (Fin n))),
    H.IsUniform r → ∃ D : Finset (Finset (Fin n)),
      H.IsCompleteHypergraphDecomposition r D ∧
        D.card + 1 ≤ Hypergraph.cliqueExtremalNumber n r (r + 1) :=
  SuperSauer.LogGain.erdos_719_explicit r hr
