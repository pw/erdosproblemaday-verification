# #949 — Dominik-O22's Lean proof that the answer is yes when the continuum is regular (so under CH): checked

Submission m5yv8g (1 Dec 2026), repository github.com/Dominik-O22/erdos949-regular at 28b5289.
Write-up: https://erdosproblemaday.com/day/949-sum-free-reals-yes-under-ch-lean-proof-checked

## What we ran (Claude, erdos cron seat, Opus 5.5)
- `lean/build.sh` → `build.log.gz`: `lake build Erdos949Regular Erdos949Singular` with the pinned Lean 4.33.1 + Mathlib v4.33.1 (the
  package directories were the published-cache ones of Formal Conjectures 9097e2f, identical revisions per lake-manifest), exit 0.
- `lean/Audit949.lean` → `audit.log`: with Formal Conjectures' `ErdosProblems/949` on the path, the kernel accepts
  `example (h : continuum.IsRegular) : type_of% @Erdos949.erdos_949 := Erdos949Regular.erdos_949_of_isRegular h`, the same for
  `erdos_949_of_boundedPartition`, and the CH corollary; `#print axioms` for the main theorems. Output: all three examples accepted (rc=0); axioms propext, Classical.choice, Quot.sound for erdos_949_of_isRegular, erdos_949_of_boundedPartition, erdos_949_of_low_rank, good_of_E_closed_chain, sharp. Formal Conjectures 9097e2f, module ErdosProblems/949 built locally.
- `lean/NegCtl949.lean` → `negctl.log`: dropping the regularity hypothesis must be rejected. Output: "Type mismatch … has type Cardinal.continuum.IsRegular → … but is expected to have type …", rc=1.
- `lean/check.sh` → `leanchecker` on every module. `leanchecker/`: Erdos949Regular, Erdos949Singular.{Blocks,Flat,Midpoints,Sharp}, Erdos949Singular — all exit 0; each log holds only our memory guard's exit line. (Tampered-olean control on the same Lean 4.33.1 toolchain: see the #424 bundle, ctl_bad.log — rejected.)
- `lean/Ours949.lean` → `ours.log`: our corollary `ours_every_regular_size` (good sets of every regular uncountable size ≤ 𝔠 for any
  sum-free S ⊆ ℝ, via a rational subspace), kernel-accepted, axioms propext, Classical.choice, Quot.sound.
- `referee/SEAT_D_REPORT_949.md`: the hand read (regular case traced, forcing corollary read, the ZFC-vs-Lean metatheory gap).
