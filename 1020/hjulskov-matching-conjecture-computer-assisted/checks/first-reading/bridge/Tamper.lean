import Erdos1020General.DyadStatement
open Erdos1020 Erdos1020.Dyad
/- Negative control: the star term dropped. This must FAIL to elaborate. -/
example {w : Domains.Region → Spot → ByteArray} (ok : verify w = true)
    (r : ℕ) (hr : 3 ≤ r) (n k : ℕ) (hk : 0 < k) (hrk : r * k - 1 ≤ n) :
    f n r k = (r * k - 1).choose r := Erdos1020.Dyad.full ok r hr n k hk hrk
