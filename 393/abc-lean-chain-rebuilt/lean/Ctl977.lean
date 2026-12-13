import Erdos977ABC
import OAI.NumberTheory.ABC.Main

/-! Main seat, erdosproblemaday.com, 2026-12-13. `FC977.maxPrimeFac` is copied verbatim from
formal-conjectures (origin/main 8d74a57) FormalConjecturesForMathlib/Data/Nat/MaxPrimeFac.lean;
the statement is FC's `Erdos977.erdos_977.variants.factorial` (tagged research open there), with
`Nat.maxPrimeFac` read as FC's definition. OpenAI's abc: openai/math 0a7d702, files unmodified.
Proof of abc ⇒ P(n!+1)/n → ∞: M. V. Prizmic, erdos977-abc-lean 9b3cec0. -/

open Filter

namespace FC977ctl

def maxPrimeFac (n : ℕ) : ℕ := if n = 1 then 1 else n.primeFactorsList.getLastI

theorem erdos_977_variants_factorial :
    Tendsto (fun n : ℕ ↦ (maxPrimeFac (n.factorial + 2) : ℝ) / n) atTop atTop := by
  have h := Erdos977.factorial_of_abc_core (fun ε hε => OAI.NumberTheory.ABC.abc ε hε)
  have e : ∀ n, maxPrimeFac n = Nat.maxPrimeFac n := fun n =>
    (Erdos977.maxPrimeFac_eq_fc n).symm
  simpa only [e] using h

end FC977ctl

#print axioms FC977ctl.erdos_977_variants_factorial
