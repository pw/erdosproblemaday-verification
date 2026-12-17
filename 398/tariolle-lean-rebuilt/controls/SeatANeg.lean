import Mathlib
import Solution
open Nat
namespace SeatANeg
theorem neg_set : {n | ∃ m, n ! + 1 = m ^ 2} = ({4, 5} : Set ℕ) := Erdos398.erdos_398
theorem neg_plus2 : {n | ∃ m, n ! + 2 = m ^ 2} = ({4, 5, 7} : Set ℕ) := Erdos398.erdos_398
theorem neg_cert : BrocardKernel.Cert 8 1000000 40321 0 := BrocardKernel.complete
end SeatANeg
