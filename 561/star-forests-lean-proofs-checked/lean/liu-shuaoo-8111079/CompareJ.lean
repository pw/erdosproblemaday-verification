import JSP452OfficialProof
import FCCheck561j
open Lean Elab Command

/-! erdos tick 2026-12-04 (ours). `FCCheck561.erdos_561` here is Formal Conjectures' 561.lean at 9097e2f9 with
(a) the namespace renamed, (b) `import FormalConjecturesUtil` replaced by the SizeRamsey module alone and
(c) the `@[category ...]` attribute line dropped (both come from FormalConjecturesUtil, absent from this project);
it is compiled to its own .olean without the submission's proof in scope. The SizeRamsey module resolves to the
project's copy, which is identical to FC's file apart from blank lines (checked separately with diff). -/

theorem bridge561j : type_of% FCCheck561.erdos_561 := JSP452Audit.StarHost.erdos_561

#print axioms bridge561j
#print axioms JSP452Audit.StarHost.erdos_561

run_cmd do
  let env ← getEnv
  let a := (env.find? ``FCCheck561.erdos_561).get!.type
  let b := (env.find? ``JSP452Audit.StarHost.erdos_561).get!.type
  logInfo m!"Expr == (FC statement vs submitted statement): {a == b}"
