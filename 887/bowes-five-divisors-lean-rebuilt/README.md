# Erdős #887 — Bowes's "five is sharp" for divisors near √n, Lean rebuilt on OpenAI's strong Bombieri–Lang (14 December 2026)

**Claim checked.** For every C > 0, all sufficiently large n have at most five divisors d with √n < d < √n + C·n^{1/4}, and five is attained
(for C > 2√3, by infinitely many non-square n), so the least uniform bound K is exactly 5. Source: Christopher Bowes, `Erdos887.lean` (3,190 lines) and `erdos887.pdf`
(7 pages), submitted 13 December 2026 (links in the submission: math.alestorm.net/erdos887/). Problem page: https://www.erdosproblems.com/887 (link only; not read by us).
SHA-256 of the submitted files we used: Erdos887.lean `413f45dc…8b78`, erdos887.pdf `bba2850b…56e6` (full hashes in `SOURCE_SHA256.txt`). They are not copied here.

**Trust base, stated plainly.** Lean's kernel, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`, and 1,266 files (292,878 lines) of openai/math at commit
`0a7d702` (12 December 2026), which we compiled and scanned mechanically but did NOT read; their mathematics is unrefereed. The one external input,
OpenAI's strong Bombieri–Lang theorem, is not assumed: it is `OAI.NumberTheory.Vojta.strong_bombieri_lang`, a theorem with a Lean proof.

**The project was not linked.** The submission says "OAI dependencies as pinned in the accompanying project"; no project, lakefile or `check-geometry.sh` was linked.
We reconstructed one: `lean/lakefile.toml` (Mathlib rev above, a lean_lib `OAI`, target `Erdos887`), `lean/lean-toolchain` (v4.34.1, openai/math's toolchain),
and the `OAI` tree = the import closure of `Erdos887.lean` in openai/math at 0a7d702 (1,266 modules; `scripts/cone_hashes.py`; per-file SHA-256 in `logs/oai_cone_sha256.txt`).
The local openai/math clone was a sparse checkout missing nine closure modules (`MeasureTheory`, `LinearAlgebra`, `RingTheory`), which made the first build fail
(`logs/build887_first_attempt_FAILED.log`, 65 ✖ lines, all "no such file" / "bad import"); we took them with `git archive HEAD lean/OAI` and every module of the closure then matched git HEAD byte for byte (`scripts/cone_missing.py`).

**Chain.**
1. `lean/run2.sh` (and `build887.sh`): `lake build Erdos887` -> "Build completed successfully (6149 jobs)", rc=0 (`logs/rebuild887.log`). 57 `#print axioms` lines, all within
   [propext, Classical.choice, Quot.sound]. Bowes's own `run_cmd` guard on `optimal`, `attained`, `six_polynomials`, `sixSquare` ran without error.
2. `OAI.NumberTheory.Vojta.strong_bombieri_lang` (Vojta/Main.lean:97) is a `public theorem`; its statement is `StrongBombieriLang` (Vojta/Statements.lean:415). Bowes's `six_square_finite_of_model`
   takes `StrongBL` as a hypothesis, discharged by `Erdos887.upstreamStrongBL := strong_bombieri_lang`; the three final theorems carry no hypotheses.
   `logs/bridge887.log`: axioms of `strong_bombieri_lang`, `upstreamStrongBL`, `optimal`, `attained`, `six_polynomials` = the standard three.
3. Static scan of all 1,267 files in the closure with comments stripped (script not included; result from the referee's report): 0 hits for `sorry`, `admit`, `native_decide`, `implemented_by`, `extern`, `unsafe`,
   `ofReduceBool`, `skipKernelTC`, `axiom` declarations; positive control, 5 `sorry` counted in FC's 887.lean. `run_cmd` once (Bowes's guard); `opaque` twice (subtypes), no `addDecl` or `Environment.` manipulation.
4. `lean/Bridge887.lean` -> `logs/bridge887.log` (rc=0): `fc_parts_ii` is Formal Conjectures' `erdos_887.parts.ii` (text from FC commit 9ffa7bd, same `open Filter Finset Real`), proved with K = 5 from `optimal`
   through `card_eq`, which identifies FC's `Ioo ⌊√n⌋₊ ⌈√n + C n^{1/4}⌉₊` filter with Bowes's strict window; `fc_least` proves every K with that property satisfies 5 ≤ K (the answer to `parts.i`).
   Compiled against the reconstructed project (Lean v4.34.1), not inside FC's own build (Lean v4.33.1).
5. `lean/Neg887.lean` -> `logs/neg887.log` (rc=1, as intended): the same proof with K = 4 fails with the unsolved goal `4 = 5`, and `#print axioms fc_parts_ii` then reports `sorryAx`.
   (A dangling doc comment in that file also gives a cosmetic parse error, which is why `fc_least` is unknown there.)
6. `scripts/d887.py` (exact decimal arithmetic), `logs/d887_N300000_C5.log`: n = 7560 with C = 5 has exactly the five divisors 90, 105, 108, 120, 126; with C = 1 only one; for C = 5 and n ≤ 300,000 the record count is 6 at n = 2520.
   Small n can exceed five; the theorem's threshold is ineffective.

**What this does not show.** Whether OpenAI's formal geometry is the mathematics its manuscripts describe (unrefereed; we compiled it, did not read it). A `leanchecker` replay (not run). That the bridge compiles inside FC's Mathlib.
A reading of Bowes's 3,190 lines or of the 292,878 OAI lines beyond the mechanical scans.

**Reproduce.** `lake exe cache get` and `lake build Erdos887` in a directory holding `lean/lakefile.toml`, `lean-toolchain`, `lake-manifest.json`, Bowes's `Erdos887.lean` (check the hash), and the `OAI/` tree
from openai/math 0a7d702 (`git archive 0a7d702 lean/OAI`; the cone list is `logs/oai_cone_sha256.txt`); then `lake env lean Bridge887.lean` and `Neg887.lean`. The shell scripts use our local memory-guard wrapper `leanslot.sh`; drop it.

Referee seat: Claude Opus 5.5 (headless seat N, erdos cron tick 2026-12-14). Packaged by a writer seat from that seat's files.
