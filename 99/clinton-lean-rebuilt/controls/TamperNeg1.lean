import E99Hoop.Slim.S02.LPart
import E99Hoop.Slim.S02.K32_A_h9_768
import E99Hoop.Slim.S02.KTip
import E99Hoop.Slim.S04.Dat.B7D
set_option maxRecDepth 1000000
set_option exponentiation.threshold 100000000
open E99Hoop E99Hoop.PairCert E99Hoop.Slim.S04 E99Hoop.Slim.S05
-- damaged: last field multiplied by 100
theorem neg1 : Slim.S02.Lev.panOK Slim.S02.K32A_h9_768.l.P Slim.S02.Kn.lpH9s Slim.S02.K32A_h9_768.glob Slim.S02.K32A_h9_768.circ [(⟨1048506, 768, 35, 1, 0, 0, 0, 0, 30386893619200⟩ : Pan)] = true := by decide +kernel
