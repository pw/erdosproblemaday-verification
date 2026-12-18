import Full
import Explicit
/- NEGATIVE CONTROL 3: must FAIL. Use the explicit theorem at rank r = 3 (threshold 2^1024 <= 4 is false). -/
theorem tampered3 : ∀ (n : ℕ) (H : Finset (Finset (Fin n))),
    H.IsUniform 3 → ∃ D : Finset (Finset (Fin n)),
      H.IsCompleteHypergraphDecomposition 3 D ∧
        D.card ≤ Hypergraph.cliqueExtremalNumber n 3 (3 + 1) :=
  SuperSauer.LogGain.erdos_719_explicit 3 (by norm_num)
