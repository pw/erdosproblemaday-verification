import Erdos393Luca
import OAI.NumberTheory.ABC.Main

/-! Main seat, erdosproblemaday.com, 2026-12-13. `FC393.f` is copied verbatim from
formal-conjectures (origin/main 8d74a57) FormalConjectures/ErdosProblems/393.lean; the theorem
statement is FC's `Erdos393.erdos_393` (tagged research open there). OpenAI's abc: openai/math
0a7d702, files unmodified. Proof of abc ⇒ f(n) → ∞: D. Veljjanoski, erdos393-palomar ec05768. -/

open Filter
open scoped Nat

namespace FC393ctl

noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | 2 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}

theorem erdos_393 : Tendsto f atTop atTop :=
  Erdos393.erdos_393.variants.luca (fun ε hε => OAI.NumberTheory.ABC.abc ε hε)

end FC393ctl

#print axioms FC393ctl.erdos_393
