import Erdos1020General.DyadRoster
open Erdos1020.Dyad Erdos1020.Domains Erdos1020.Slice.Traces.Moments Erdos1020.Symbolic

namespace HCDump
def zone : Region → String
  | .low => "low" | .high => "high" | .middle => "middle" | .far => "far"
  | .small => "small" | .medium => "medium" | .large => "large"
def area : Wire.Area → String
  | .four => "four" | .grid => "grid" | .x => "x" | .y => "y" | .corner => "corner"
def js (l : List String) : String := "[" ++ ",".intercalate l ++ "]"
def jn (l : List Nat) := js (l.map toString)
def sp (p : Span) := jn [p.a,p.b,p.c,p.d]
def spot : Spot → String
  | .fixed m r => js ["\"p\"", toString m, toString r]
  | .horizontal r x => js ["\"x\"", toString r, sp x]
  | .vertical m y => js ["\"y\"", toString m, sp y]
  | .corner x y => js ["\"c\"", sp x, sp y]
def pw (p : Power) := jn [p.m,p.r,p.b,p.B,p.bt,p.Bt,p.g]
def poly (p : P) := js (p.map fun (q,c) => js [pw q, toString c])
def terms (t : Terms Nat Int) := js (t.map fun (i,c) => js [toString i, toString c])
def chain (c : Chain) := "{\"nodes\":" ++ js (c.nodes.map fun (a,b) => jn [a,b]) ++ ",\"outputs\":" ++ jn c.outputs.toList ++ "}"
def lin (l : Linear) := "{\"powers\":" ++ js (l.powers.toList.map pw) ++ ",\"forms\":" ++ js (l.forms.toList.map terms) ++ "}"
def bunch (b : Bunch) := js [toString b.id, jn b.rows]
def spanName (p : Span) := s!"{p.a}-{p.b}-{p.c}-{p.d}"
def key : Spot → String
  | .fixed m r => s!"p-{m}-{r}"
  | .horizontal r x => s!"x-{r}-{spanName x}"
  | .vertical m y => s!"y-{m}-{spanName y}"
  | .corner x y => s!"c-{spanName x}-{spanName y}"
end HCDump
open HCDump

def main (args : List String) : IO Unit := do
  let out := args.headD "."
  for z in zones do
    for a in areas do
      let tag := area a ++ "-" ++ zone z
      let some t := setup a z | throw (IO.userError s!"setup failed {tag}")
      let g := group z a
      let n := g.length
      for i in [10, (n/2)/10*10] do
        match g[i]? with
        | none => pure ()
        | some p =>
          let bytes ← IO.FS.readBinFile ((System.FilePath.mk "/home/exedev/MathDyad/subs-1222/S39/data") / zone z / key p)
          let sc := t.read p bytes
          IO.println s!"VAL {tag} {i} {key p} {sc.val} {sc.ok}"
          (← IO.getStdout).flush
      if (← System.FilePath.pathExists (out ++ "/" ++ tag ++ ".json")) then continue
      let c := t.compiled
      let s := "{\"tag\":\"" ++ tag ++ "\",\"den\":" ++ toString t.den ++ ",\"ds\":" ++ jn t.ds ++
        ",\"caps\":" ++ jn t.caps.toList ++
        ",\"cols\":" ++ js (t.layout.cols.toList.map fun l => js (l.map bunch)) ++
        ",\"palette\":" ++ js (t.layout.palette.toList.map fun f => "{\"num\":" ++ poly f.num ++ ",\"ds\":" ++ jn f.ds ++ "}") ++
        ",\"numerators\":" ++ lin c.numerators ++ ",\"denom\":" ++ lin c.denom ++
        ",\"powers\":" ++ chain c.powers ++ ",\"denomPowers\":" ++ chain c.denomPowers ++ ",\"divisors\":" ++ chain c.divisors ++
        ",\"bank\":" ++ js ((reversed Gate.bank).toList.map poly) ++
        ",\"spots\":" ++ js ((group z a).map spot) ++ "}"
      IO.FS.writeFile (out ++ "/" ++ tag ++ ".json") s
      IO.println s!"{tag} {(group z a).length}"
