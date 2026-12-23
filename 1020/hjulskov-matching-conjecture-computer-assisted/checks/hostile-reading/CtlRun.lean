import Erdos1020General.DyadRoster
open Erdos1020.Dyad
/-! Negative control: the all-empty witness must be rejected by `verify`. Also count the roster. -/
def main : IO Unit := do
  let n := (zones.flatMap fun z => areas.map fun a => (group z a).length).foldl (· + ·) 0
  IO.println s!"roster keys over the six regions: {n}"
  (← IO.getStdout).flush
  IO.println s!"verify (empty witness) = {verify (fun _ _ => ByteArray.empty)}"
