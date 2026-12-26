import Classification
open E612

-- statement restated from the 1989 conjecture (i), independently of the repo's EPPTAt
example (r d : ℕ) (hr : 2 ≤ r) (hd : 2 ≤ d) (hdiv : (r - 1) * (3 * r + 2) ∣ d) :
    (∃ (C : ℝ) (N : ℕ), ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      G.Connected → G.CliqueFree (2*r) → G.minDegree = d → N ≤ Fintype.card V →
      (G.diam : ℝ) ≤ (2*((r:ℝ)-1)*(3*(r:ℝ)+2)) / ((2*(r:ℝ)^2-1)*(d:ℝ)) * (Fintype.card V : ℝ) + C)
    ↔ (r,d) ∈ ([(2,8), (3,22), (3,44), (4,42), (4,84), (5,68), (5,136), (6,100), (7,138),
      (8,182), (9,232), (10,288)] : List (ℕ × ℕ)) :=
  erdos612_eppt_classification r d hr hd hdiv

#print axioms E612.erdos612_eppt_classification

-- negative control: the list with (2,8) removed must be rejected
example (r d : ℕ) (hr : 2 ≤ r) (hd : 2 ≤ d) (hdiv : (r - 1) * (3 * r + 2) ∣ d) :
    EPPTAt r d ↔ (r,d) ∈ ([(3,22)] : List (ℕ × ℕ)) :=
  erdos612_eppt_classification r d hr hd hdiv
