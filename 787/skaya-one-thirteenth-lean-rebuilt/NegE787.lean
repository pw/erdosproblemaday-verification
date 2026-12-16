import Audit787
-- NC1 must FAIL: exponent 14/13 raised to 15/13
example : ∃ c : ℝ, 0 < c ∧ ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n →
    (∀ A : Finset ℝ, A.card = n → ∃ B : Finset ℝ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (15/13 : ℝ) /
        (Real.log (Real.log (n : ℝ))) ^ (22/13 : ℝ) ≤ (B.card : ℝ)) ∧
    (∀ A : Finset ℤ, A.card = n → ∃ B : Finset ℤ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (15/13 : ℝ) /
        (Real.log (Real.log (n : ℝ))) ^ (22/13 : ℝ) ≤ (B.card : ℝ)) :=
  Independent787.every_host
-- NC2 must FAIL: log log denominator dropped
example : ∃ c : ℝ, 0 < c ∧ ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n →
    (∀ A : Finset ℝ, A.card = n → ∃ B : Finset ℝ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (14/13 : ℝ) ≤ (B.card : ℝ)) ∧
    (∀ A : Finset ℤ, A.card = n → ∃ B : Finset ℤ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (14/13 : ℝ) ≤ (B.card : ℝ)) :=
  Independent787.every_host
-- NC3 must FAIL: distinctness dropped (x = y allowed, a strictly stronger sum-free demand)
example : ∃ c : ℝ, 0 < c ∧ ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n →
    (∀ A : Finset ℝ, A.card = n → ∃ B : Finset ℝ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (14/13 : ℝ) /
        (Real.log (Real.log (n : ℝ))) ^ (22/13 : ℝ) ≤ (B.card : ℝ)) ∧
    (∀ A : Finset ℤ, A.card = n → ∃ B : Finset ℤ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (14/13 : ℝ) /
        (Real.log (Real.log (n : ℝ))) ^ (22/13 : ℝ) ≤ (B.card : ℝ)) :=
  Independent787.every_host
