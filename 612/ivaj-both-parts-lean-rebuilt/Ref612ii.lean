import OddInfinite
open E612.Odd.Ranges

-- Our restatement (26 Dec 2026) of Erdős–Pach–Pollack–Tuza (ii) for large ranks, written from the 1989 statement:
-- connected K_{2r+1}-free graphs of minimum degree d = t(3r-1); is diam ≤ (3r-1)/(r d)·n + O_{r,d}(1)?
-- Claim checked: for every r ≥ 553313207425537 and every t ≥ 1 the bound holds (for all large orders) iff t ≤ 9.
example (r t : ℕ) (hr : 553313207425537 ≤ r) (ht : 1 ≤ t) :
    (∃ (C : ℝ) (N : ℕ), ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      N ≤ Fintype.card V → G.Connected → G.CliqueFree (2*r+1) → G.minDegree = t*(3*r-1) →
      (G.diam : ℝ) ≤ (3*(r:ℝ)-1)/(r*(t*(3*r-1) : ℕ)) * Fintype.card V + C)
    ↔ t ≤ 9 := by
  have h1 : 2 ≤ 3*r-1 := by omega
  have hd : 2 ≤ t*(3*r-1) := le_trans h1 (Nat.le_mul_of_pos_left _ (by omega))
  rw [large_asymptotic hr hd (Dvd.intro_left t rfl)]
  constructor
  · intro h; exact (Nat.mul_le_mul_right_iff (by omega : 0 < 3*r-1)).mp h
  · intro h; exact Nat.mul_le_mul_right _ h

#print axioms E612.Odd.Ranges.large_asymptotic
#print axioms E612.Odd.Ranges.large_iff
#print axioms E612.Odd.Ranges.explicit_sharp
#print axioms E612.Odd.Ranges.resolve_original
#print axioms E612.Odd.Ranges.finite_pending

-- negative control: claiming the bound up to t = 10 must be rejected
example (r t : ℕ) (hr : 553313207425537 ≤ r) (ht : 1 ≤ t) :
    E612.Odd.Claim r (t*(3*r-1)) ↔ t ≤ 10 := by
  rw [large_iff hr (by omega)]
