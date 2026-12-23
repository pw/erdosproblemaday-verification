import Erdos1020General.DyadStatement
open Erdos1020.Dyad
/-- negative control: the empty witness must be rejected -/
#eval verify (fun _ _ => ByteArray.empty)
#eval (zones.flatMap fun z => areas.map fun a => (group z a).length).foldl (· + ·) 0
