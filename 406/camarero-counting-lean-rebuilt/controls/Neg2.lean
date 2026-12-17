import Counting
open Erdos406.Counting
-- NEGATIVE CONTROL 2: tightened enclosure. Must FAIL.
example : (57716456 / 100000000 : ℝ) < beta := beta_bounds.1
