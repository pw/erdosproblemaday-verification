import Mathlib
import Solution

open Nat
namespace SeatABridge
-- FC 398.lean statement retyped verbatim (FC elaborates it with all of Mathlib imported)
theorem fc_398 : {n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7} := Erdos398.erdos_398
end SeatABridge

open Lean Meta in
run_meta do
  let a := (← getConstInfo ``SeatABridge.fc_398).type
  let b := (← getConstInfo ``Erdos398.erdos_398).type
  logInfo m!"syntactic Expr equality of types (FC-retyped vs submitted): {a == b}"

#print axioms SeatABridge.fc_398
#print axioms Erdos398.erdos_398
#print axioms BrocardKernel.complete
#print axioms OAI.NumberTheory.Beal.Spectral.inequality
#print axioms brocard_bound
