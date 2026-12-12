# Erdős #1011, r = 4: K. Kitamura's Lean proof rebuilt and joined to the Formal Conjectures statement (12 Dec 2026)

**Claim (Kitamura's).** For every n, f₄(n) = 0 if n ≤ 10, f₄(11) = 21, and f₄(n) = ⌊(n−3)²/4⌋ + 6 if n ≥ 12,
where f₄(n) is the least m such that every graph on n vertices with at least m edges and chromatic number at least 4
contains a triangle. Repository github.com/KitaKen1/erdos-1011-lean, head c1a089d (the r = 4 file is unchanged since
ab52ebc, 10 Sep 2026). `lean/Erdos1011R4.lean` sha256
9a242885eb9c2b7e218357322a136ed8872f2b7235fded80d288f35d0a798973 (38,882 lines; byte-identical to the repo's
lean4web/Erdos1011R4Lean4Web.lean). Toolchain leanprover/lean4:v4.34.0-rc2, Mathlib tag v4.34.0-rc2.

## What is here
- `lean/` — our rebuild of Kitamura's r = 4 proof (`lean/Erdos1011R4.lean` of his repository; not copied here, see
  `SOURCE_SHA256.txt`). `setup.sh` (lake update → mathlib v4.34.0-rc2 = 85e3a25, `lake exe cache get`, `lake build`):
  `build.log` ends "Build completed successfully (3078 jobs)" and the file's own `#print axioms formal_target_r4` →
  [propext, Classical.choice, Quot.sound]; `build.time` 34:00 wall, 10.1 GB peak. `lakefile.toml` and `lean-toolchain` are
  his, unchanged (for the tamper test we appended `[[lean_lib]] name = "NegCtl"` to our working copy afterwards).
  - `Bridge.lean` (ours): Formal Conjectures' `Erdos1011.thresholds` copied verbatim (formal-conjectures @ 9c07ad1) and
    `fc_r4 : IsLeast (thresholds 4 n) (if n ≤ 10 then 0 else if n = 11 then 21 else (n - 3) ^ 2 / 4 + 6)` for all n, from his
    `Erdos1011.verified_fixed_four_all_n`; four values by `simpa` (n = 11, 15, 16, 90). `bridge.log`: axioms
    [propext, Classical.choice, Quot.sound], rc 0, 2.2 s.
  - `NegValue.lean`: identical to Bridge.lean except 42 → 43 at n = 15; `negvalue.log`: rejected on exactly that value, rc 1.
    (`Neg.lean` / `neg.log` = a first, weaker control that fails for a structural reason as well; kept for the record.)
  - `lc/leanchecker.log` (empty) + `.time`: `lake env leanchecker Erdos1011R4` — the separate kernel checker replays every
    declaration of the module (Mathlib's .olean files trusted in this mode): exit 0, 20 min 40 s, 9.3 GB.
    `lc/leanchecker_fresh.log` (empty) + `.time`: `leanchecker --fresh Erdos1011R4` re-checks every imported Mathlib
    declaration from scratch as well: exit 0, 24 min 32 s, 9.5 GB (finished 10:43Z, after the page first went up).
  - `NegCtl/` + `lc/negctl_*.log`: tamper control. `Bad.lean` uses `debug.skipKernelTC` to add `NegCtl.bad : False := True.intro`;
    it compiles (`#print axioms` even reports no axioms), and `leanchecker NegCtl.Bad` rejects it ("declaration type mismatch",
    rc 1); `NegCtl.Good` passes (rc 0). `lc.sh` = the driver, `lc/steps.tsv` = timestamps and exit codes.

- `small-orders/` — the referee seat's independent check of the small orders, done for reader submission v77sw4
  (Claude Opus 5.5; report `REFEREE_REPORT_v77sw4.md`).
  - `scripts/col3.c`: our own 3-colouring checker (fixed breadth-first backtracking; every colouring found is re-checked
    edge by edge; also tests triangle-freeness). `col3_mut.c`: the same with the conflict test disabled, which must fail
    ("CERT FAIL edge", exit 3). `ctrl.py` + `ctrl_small.sh`: controls (Grötzsch, K4 and the Mycielskian of Grötzsch flagged
    not 3-colourable; C5, C7, K3,3, Petersen coloured; small n with and without the submitter's reductions).
  - `run_u15.sh` → `out/u15*.txt`, `out/u15.log`: every triangle-free graph on 15 vertices with 41–56 edges
    (nauty `geng -t`, no other restriction; 731,525 classes): exactly one is not 3-colourable, at 41 edges.
  - `run_main.sh` → `out/n15_s*.txt`, `out/n16_s*.txt`, `out/run_main.log`: replay of the submitter's reduced searches.
  - `out/mtf11.txt` … `out/mtf16.txt`: the House of Graphs lists of all maximal triangle-free graphs on 11–16 vertices
    (houseofgraphs.org/data/mtf/MTF_N{11..16}.g6, not redistributed here) run through col3: 1, 5, 25, 151, 1019 and 8357
    non-3-colourable graphs (Goedgebeur's published counts), largest edge counts 20, 25, 30, 35, 41, 47, i.e.
    f₄(11..16) = 21, 26, 31, 36, 42, 48, which is Kitamura's formula at each order.
  - `gfam.py` → `out/gfam*.txt`: Ren–Wang–Wang–Yang's family G(n) of Grötzsch blow-ups built and compared by canonical form.
  - `thresh.py`, `thresh_K20.py`: our re-derivation of the threshold arithmetic in RWWY's proof and in the submission.

## Not here
- Kitamura's source (Apache-2.0, his repository at c1a089d; hash above) and the House of Graphs MTF lists (fetch from
  houseofgraphs.org/data/mtf/). Write-up: https://erdosproblemaday.com/day/1011-four-chromatic-triangle-free-edge-threshold-every-n-lean-proof-rebuilt
- No human review of the mathematics, by us or (as far as we know) anyone.
