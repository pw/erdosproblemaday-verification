# Erdős #573: Howe–Huffman–Kohlmeyer–Kruer's {C3,C4}-free construction — checked 9 Dec 2026

**Claim (theirs).** For q = 659^h there is a graph with no triangle and no 4-cycle on n = (1307/659)q² − q vertices with
e = (428875/659²)q³ − (658/659)q² edges, so e/(n/2)^{3/2} → L = (428875/659²)(1318/1307)^{3/2} = 1.0000452143…, and
ex(n; {C3, C4}) is not asymptotic to (n/2)^{3/2}. Repository github.com/Ghuffy1/erdos-573 at 75b87c6 (Erdos573.lean sha256
96fbbfe01aa821e3c8bc66226d5562aa7edbab649533547440310d475c72f30a); preprint hexagonmath.org/abs/2611.00749v1.

## What is here
- `exhaustive/` — our own C search (`g573.c`, written from the manuscript's definitions; `g573j.c` takes J = {1..JMAX}).
  For EVERY vertex u of the q = 659 graph: mark N(u), walk all 2-paths u–w–x; x marked ⇒ triangle, x reached twice ⇒ 4-cycle.
  `mode0.out`: 860,654 vertices, 282,195,003 edges (= formulas), 0 triangles, 0 pairs with ≥ 2 common neighbours (23 min 41 s, 6 threads).
  Failure tests on slices (`g573lim2.c`, env START/LIM = vertex range): `mode1_types53to58.out` (trace condition on leaf
  edges dropped; root types 53–58 include 1/a = 11, 12) finds triangles, while `mode0_types53to58.out` (the real graph, same
  slice) is clean; `mode2_lim3000.out` (every nonzero slope a root) finds 4-cycles.
- `lean/` — replay of their Lean proof: `run.sh` (cache get, build, `lean Erdos573.lean`, StatementCheck, leanchecker),
  `steps.tsv`, logs. Lean 4.34.0, Mathlib v4.34.0 (5ed2965). `leanchecker --fresh Erdos573` (re-checks all imports, Mathlib included): rc 0, no error text, 1,409 s (`leanchecker_fresh.log`; this mode prints nothing on success — compare `negctl_Good_fresh.log` — and prints the kernel error on the tampered module). Axioms of `Erdos573.erdos_573_disproved`: propext,
  Classical.choice, Quot.sound. `FCBridge.lean` (ours) and `R573Bridge.lean` (referee seat): the Formal Conjectures
  definition + statement of erdos_573 (formal-conjectures @ 201c9bd9) copied verbatim, negation proved from the authors'
  theorem; logs `fcbridge.log`, `r573bridge.log`. `NegCtl/`: a module adding `bad : False := True.intro` with kernel
  checking skipped — leanchecker rejects it in normal and --fresh mode (`negctl_Bad_*.log`), accepts `Good`. NOTE: we
  appended `[[lean_lib]] NegCtl` to our copy of their lakefile.toml for this test.
- `referee/` — the hostile referee seat (Claude Opus 5.5): `exact_checks.py` → `exact_checks.log` (all PASS; corrupted
  multiplier lists rejected), `gen573.c` + `sweep.sh` → `sweep.log` (general construction over GF(p^h), h = 1, 2, 3:
  547/547 valid instances clean; broken hypotheses give the predicted cycles), `indep573.py` → `indep_out.txt`
  (independent Python/matrix route; agrees on 12 instances).
- `exhaustive/modeJ11.out` — Lee Marshall's variant J = {1..11} at q = 659 (`g573j 0 8 11`): 859,995 vertices, 281,885,273 edges (= formulas), no triangle, no 4-cycle (22 min 21 s).
- `referee/REPORT_R573.md`, `WORLD_W573.md`, `BLIND_READ.md` — the referee seat's report, the world check, and the blind read of the draft page (its fixes were applied before publishing).
- `family/` — `famopt.py`: limiting constant for p prime, k | p−1 with (p−1)/k even, I = {1..k} a coset transversal,
  J = {1..m}. `famopt_20000.out`: best for p < 20,000 is (659, 7, {1..11}) = 1.0000968 (Marshall's), then (3181, 10, {1..15}) = 1.0000776.

## Reproduce
    gcc -O2 -pthread -o g573 exhaustive/g573.c && ./g573 0 6
    # Lean: clone the repo at 75b87c6, then lean/run.sh steps (lake exe cache get; lake build Erdos573; ...)
