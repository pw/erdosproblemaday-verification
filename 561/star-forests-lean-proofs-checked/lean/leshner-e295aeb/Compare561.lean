import Erdos561
import FCCheck561
open Lean Elab Command

/-! erdos tick 2026-12-04 (ours). `FCCheck561.erdos_561` is Formal Conjectures' file
FormalConjectures/ErdosProblems/561.lean at 9097e2f9 with only the namespace renamed
(Erdos561 -> FCCheck561), compiled to its own .olean WITHOUT the submission's library in scope.
1. bridge561: the kernel accepts the submitted theorem as a proof of FC's statement.
2. the two statement Exprs are syntactically identical (Expr ==), after the namespace rename. -/

theorem bridge561 : type_of% FCCheck561.erdos_561 := Erdos561.erdos_561

#print axioms bridge561
#print axioms Erdos561.erdos_561

run_cmd do
  let env ← getEnv
  let a := (env.find? ``FCCheck561.erdos_561).get!.type
  let b := (env.find? ``Erdos561.erdos_561).get!.type
  logInfo m!"Expr == (FC statement vs submitted statement): {a == b}"
  logInfo m!"constants in FC statement: {(a.getUsedConstants.qsort (·.lt ·)).toList}"
  logInfo m!"constants in submitted statement: {(b.getUsedConstants.qsort (·.lt ·)).toList}"
