import Folkman.Record.GroupSegment
namespace Folkman.Solution.RoundTwo.Record
set_option maxHeartbeats 0
set_option maxRecDepth 100000
recordNumerals "/home/exedev/MathDyad/subs-1207/U/tamper/Group0000_good.bin" 51000 10
noncomputable def subtotal0 (g : Nat) : Int := (if g < 5 then (if g < 2 then (if g < 1 then number51000 else number51001) else (if g < 3 then number51002 else (if g < 4 then number51003 else number51004))) else (if g < 7 then (if g < 6 then number51005 else number51006) else (if g < 8 then number51007 else (if g < 9 then number51008 else number51009))))
theorem piece0 (g : Fin 10) : piece g.val 0 64=subtotal0 g.val := by decide +kernel +revert
end Folkman.Solution.RoundTwo.Record
