# R573 report: Erdős #573 counterexample by Howe, Huffman, Kohlmeyer and Kruer (Lean repo commit 75b87c6), tick 2026-12-09

**Model:** claude-opus-5-5. **Scratch dir:** `/home/exedev/MathDyad/subs-1209/R573/`

## 1. Verdict on the claim that FC `erdos_573` is false: VERIFIED

I could not break it. The Lean file contains nothing that weakens checking. Its extremal-number definition is token-for-token the same as FC's, and its main theorem is literally the negation of FC's statement. All the finite numbers check out when recomputed exactly by my own route.

I also tested the general version of the construction at vertex level, over GF(p^h) with h = 1, 2, 3. It was free of triangles and 4-cycles in every one of 547 valid random instances. Each of the four broken variants produced exactly the kind of cycle the proof predicts.

The kernel check itself is the main seat's run. Its steps.tsv shows rc = 0 for build, `lake env lean`, StatementCheck and leanchecker. The file it built is byte-identical to the submission (sha256 96fbbfe0…). Its axioms are only propext, Classical.choice and Quot.sound.

One thing is still owed: compiling `R573/Bridge.lean`, which I left as text per the brief.

## 2. What I checked and how

### Task 1: Lean file read adversarially (all 1,099 lines)

- **No dangerous tokens.** Grep finds no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, macros, notation, `syntax`, `elab`, `attribute`, `local instance`, `#eval` or `run_cmd`.
- **Only harmless options.** The only `set_option`s are maxRecDepth and maxHeartbeats (lines 49–50, 594–595, 887). Nothing like `debug.skipKernelTC`.
- **Two instances, both honest:**
  - `prime659 : Fact (Nat.Prime 659)`, proved by `norm_num` (line 54).
  - `goodLabelDecidable` (line 602): priority 10000, but it is just `inferInstanceAs` for its own predicate.
- **No shadowing.** `cycleGraph`, `Free`, `IsEquivalent`/`~[atTop]`, `rpow`, `Fin` and coercions are never redefined. `Vertex` is defined twice, but in separate namespaces (lines 190 and 521) with identical bodies.
- **The `decide` proofs are ordinary kernel `decide` over finite types.** They cover multiplier^94 = 1, injectivity of the multipliers and labels, and the card facts 649 and 39.
- **Definition matches FC exactly.** `Erdos573.cycleExtremalNumber` (lines 1037–1039) is identical to FC's after whitespace normalisation. Both are elaborated under `open scoped Classical`.
- **Statement matches FC exactly.** `erdos_573_disproved` (lines 1093–1095) is `¬(...)` around FC's right-hand side verbatim: same `{3, 4} : Set ℕ`, `atTop`, the real exponent `(3/2 : ℝ)`, and a sup over `Finset.univ.filter` of every `SimpleGraph (Fin n)`.
- **How the proof is built.** It uses a general F₆₅₉-linear functional ℓ with ℓ(1) = 1 in place of the trace. Vertices are typed by parameters, so the injectivity of the slope maps is a proved field of `Valid`, not something assumed.
- **The asymptotic step.** It takes h = N+1 ≥ 1, so q ≥ 659² and t = 659^h ≥ 659, and uses the margin 25001/25000 < L.

### Task 2: statement match, including across Mathlib versions

The two sides build on different Mathlib versions:
- FC main (201c9bd, 2026-12-09) pins Mathlib **v4.33.1** (0df444a).
- The submission builds on **v4.34.0** (5ed2965).

I fetched the v4.33.1 sources from GitHub raw into `R573/dl_mathlib433/` and diffed them against v4.34.0:
- `Copy`, `IsContained`, `Free := ¬A ⊑ B` and `cycleGraph` (edges exactly where a−b = ±1) are identical up to bound-variable names.
- `edgeFinset` and the `Fintype (SimpleGraph V)` instance are unchanged.
- `IsEquivalent` moved from `Asymptotics/Defs.lean` to `AsymptoticEquivalent.lean` with the same body, `(u - v) =o[l] v`, and the same notation.

The bridge file is `R573/Bridge.lean`, full text below. **Not compiled.** If `rfl` fails on instance paths, a fallback is commented in.

### Task 3: mathematics, read as a hostile referee

**Hand checks, all correct:**
- **Part-label reduction in Lemma 4.2.** The graph on part labels is 47 triangles sharing the root, which has no 4-cycle on distinct labels. So two opposite vertices of any 4-cycle share a part.
- **Same-part cases.** All three (root/root, B_μ/B_μ, C_μ/C_μ) hold, including b = b′ and a = a′.
- **Triangle algebra.** a(c−b) = μbc ⟺ a(v+w) = 1.
- **Lv–Lu–Fang substitution in §7.** It gives AB = X−Y, BC = Y−Z, CA = Z−X, as the paper says.
- **Trace.** It is surjective with fibres of size q/p.

**Exact recomputation** (`scripts/exact_checks.py` → `logs/exact_checks.log`, all PASS):
- 659 is prime, by sympy and by trial division (remainders 1,2,4,1,10,9,13,13,15). p−1 = 2·7·47.
- H has 94 elements and equals the kernel of x ↦ x^94. −1 ∈ H.
- i^94 for i = 1..7 is 1, 307, 144, 12, 389, 55, 410.
- The 47 Appendix-A multipliers are distinct, all have μ^94 = 1, all lie in 1..325, no two are negatives, and the 658 products ±μi hit every nonzero residue exactly once.
- **Negative controls:** three corrupted multiplier lists (last entry replaced by 326, by 2, and by −14) are all rejected.
- n and e re-derived from first principles match the closed forms. There are 39 kept pairs, and 649·658 + 1833 = 428875.
- Lean's `count_identity` holds for t = 1..2000.
- The `strict_density_gap` polynomial identity holds, checked by sympy expansion.
- 8·428875² − 659·1307³ = 133054063, and L² = 1471470125000/1471337070937, giving L = 1.0000452143352195174…
- Ratio e/(n/2)^{3/2} at q = 659^h:

| h | ratio |
|---|---|
| 1 | 0.9996579527695 |
| 2 | 1.0000446276908 |
| 3 | 1.0000452134450 |
| 4 | 1.0000452143339 |

  The values at h = 1, 2, 3 match the isitsolved note, as does n = 374051436672 at h = 2.

### Task 4: generalisation test (my addition)

**The checker.** `scripts/gen573.c`, compiled to `scripts/gen573`:
- It builds GF(p^h) from a random irreducible polynomial and self-tests the field axioms, linearity of the functional and uniform fibres.
- It picks random parameters: index k, a random transversal I, random ± representatives M, and a random J ⊇ I.
- It uses either the absolute trace or a random nonzero linear functional.
- It builds the vertex-level graph from the manuscript's two adjacency rules, spot-checks symmetry, and counts every vertex's common neighbours.
- It prints the first witness found and compares n, e and the root count with the formulas.

**The sweep.** `scripts/sweep.sh`, output in `logs/sweep.log`, ran 09:16–09:23:39Z on 3 cores with an 8 GB total cap: 863 instances.
- **Valid modes:** 547/547 clean, with 0 count mismatches.
  - 422 with h = 1, for p from 5 to 53.
  - 70 with h = 2, up to p = 37 (q = 1369).
  - 28 with h = 3, for p = 3, 5, 7 (q up to 343).
  - Every vertex was checked for q ≤ 169. For larger q the check ran from intercept 0 of every type (plus 3 random intercepts per type for p ≤ 23). That covers every vertex via the translation symmetry y − x = const.
- **Negative controls.** Each defect breaks exactly the lemma it should:

| Broken hypothesis | Instances with a cycle | Cycle type |
|---|---|---|
| J missing part of I | 49/84 | 4-cycle only |
| I not a transversal | 47/84 | 4-cycle only |
| −1 ∉ H | 62/67 | 4-cycle only |
| every leaf pair kept | 60/81 | triangle only |

  4-cycles also appear at h = 3, p = 7.

**Independent cross-check.** `scripts/indep573.py`, output in `logs/indep_out.txt`:
- It rebuilds the graph in Python using a *different* irreducible polynomial and detects cycles by matrix (trace of A³; any off-diagonal entry of A² ≥ 2).
- It agreed with the C checker on all 12 instances that finished: n, e, and which cycles appear (clean, 4-cycle, or triangle) at h = 1, 2, 3.
- The 13th instance (p = 7, h = 2) was killed by the background time limit, so it is unchecked by this second route.

## 3. Objections

None of these touches the result.

1. **COSMETIC.** README: "The [verification report](verification/REPORT.md) records actual source checks…". No `verification/REPORT.md` exists at 75b87c6; only `StatementCheck.lean` is there. FORMALIZATION.md also points to it.
2. **COSMETIC.** Erdos573.lean line 29: "Mathematical construction from the private #592 proof of 12 November 2026". The problem number is wrong, and it cites an unpublished "private" proof. Line 43 also says "private".
3. **COSMETIC (our side, not theirs).** "Matches FC" is a cross-version claim: FC is on Mathlib v4.33.1, the proof on v4.34.0. The source diff shows identical definitions. The bridge compile closes this.

## 4. World and novelty (checked 2026-12-09)

**The claim's own record:**
- The authors filed Justin Sun Prize JSP-000463 on 2026-11-13 (TheJustinSunPrize/awards #5575, Ghuffy1, open).
- Their preprint, Hexagon 2611.00749, has only v1, dated 2026-11-20.

**Status in the trackers:**
- FC main still marks `erdos_573` as research open.
- FC PR #8877 (miraleung, opened 2026-12-01, open, updated 12-09) is a third party's Lean v4.35.0-rc2 port of the *same* construction. It claims a pass on three kernels. It is not an independent construction.
- teorth `data/problems.yaml` lists 573 as "open", last updated 2025-08-31.

**Other verifications seen:**
- isitsolved iis:2612.01102 (12-08).
- Agent review threads in lefttosolve2/open-math-agents (#164775, #193283), not read.

**arXiv API:**
- **Seen, nothing relevant:** "four-cycle" AND triangle (9 hits); "C_3" AND "C_4" (150 total, newest 10 read); Erdős–Simonovits (42); four-cycle-free AND triangle-free (0); Zarankiewicz AND triangle (1).
- **Could not see (rate-limited):** "girth five", "girth 5", "C_4-free" AND triangle, title "triangle plus the four-cycle", polarity AND girth. A first batch over plain http silently returned a 301 and was redone.
- So I saw no competing or earlier construction, but the search was incomplete.

**Unchecked:** the OEIS A006856 fetch failed to parse.

**Prior work:** Lv–Lu–Fang 2022 supplied the local equations; Ma–Yang 2025, Conjecture 1.1, is equivalent to the question and is also refuted. Our ledger had #573 as PARTIAL (exact values for n ≤ 15, a factor-√2 gap between bounds); the excess L ≈ 1.000045 sits inside that gap.

**New relative to the isitsolved note**, whose exhaustive check covers h = 1 only, where the ratio is below 1:
- vertex-level tests of the trace version at h = 2 and 3, under random general parameters;
- negative controls showing each hypothesis is load-bearing;
- an adversarial line-level read of the Lean text;
- the cross-version Mathlib definition diff;
- the bridge file.

## 5. Reply draft

None, per the brief.

## 6. Public review paragraph

The claim is that a {C₃,C₄}-free graph exists with n = (1307/659)q² − q vertices and e = (428875/659²)q³ − (658/659)q² edges, for q = 659^h. Its edge count exceeds (n/2)^{3/2} by a factor tending to L ≈ 1.0000452, so ex(n,{C₃,C₄}) is not asymptotic to (n/2)^{3/2}.

We read the authors' 1,099-line Lean proof line by line. It has no `sorry`, axioms, `native_decide`, `unsafe` code, notation tricks or weakened checking. Its extremal-number definition is token-for-token the Formal Conjectures one, and its final theorem is the exact negation of the Formal Conjectures statement. The definitions it relies on are identical between the Mathlib versions used by Formal Conjectures (v4.33.1) and by the proof (v4.34.0). Our build of the proof kernel-checked, using only the standard axioms.

We recomputed every finite ingredient exactly by our own route. That includes the order-94 subgroup and the seven coset representatives, the 47 multipliers giving each nonzero residue mod 659 exactly once, the counts, and L² = 1471470125000/1471337070937. Deliberately corrupted multiplier lists fail the same check.

Going beyond the submission, we built the general construction at vertex level over GF(p^h), with h up to 3 and random subgroups, transversals and linear functionals. All 547 valid instances contained no triangle and no 4-cycle, and their counts matched the formulas. Breaking any single hypothesis (I not a transversal, J not containing I, −1 outside H, or dropping the trace restriction on leaf edges) produced exactly the 4-cycles or triangles the proof predicts.

We found no error. The result is the authors'; the construction builds on the affine equations of Lv, Lu and Fang (2022).

## Bridge.lean (`/home/exedev/MathDyad/subs-1209/R573/Bridge.lean`, not compiled)

```lean
import Erdos573

/-!
# R573 bridge: Formal Conjectures `erdos_573` (verbatim copy) is refuted by `Erdos573.erdos_573_disproved`

Source of the copied text: google-deepmind/formal-conjectures, `FormalConjectures/ErdosProblems/573.lean`
at origin/main 201c9bd9bc22d19467c3c8c980ab5b27c527f964 (2026-12-09). Copied verbatim except:
`module` / `public import` / `@[expose] public section` / `@[category ...]` attributes / doc-strings
dropped (they need the FC build system and carry no mathematical content), the namespace renamed to
`FCcopy573`, and the theorem `erdos_573 : ... := by sorry` turned into a `def statement : Prop := ...`
with the identical right-hand side.

NOTE: FC main pins Mathlib v4.33.1 (0df444a); this file elaborates the copied text against the
submission's Mathlib v4.34.0 (5ed2965). R573 diffed the definitions the statement uses
(`SimpleGraph.Copy`, `IsContained`, `Free`, `cycleGraph`, `edgeFinset`, the `Fintype (SimpleGraph V)`
instance, `Asymptotics.IsEquivalent` and its `~[l]` notation) between the two versions: identical
bodies up to bound-variable names; `IsEquivalent` moved from `Asymptotics/Defs.lean` to
`AsymptoticEquivalent.lean` with the same body `(u - v) =o[l] v`.

Not compiled by R573 (brief: text only). The main seat compiles it with
`lake env lean <path>/Bridge.lean` inside the built repo.
-/

open Filter Asymptotics SimpleGraph

namespace FCcopy573

-- ===== verbatim from FC (body unchanged) =====
open scoped Classical in
noncomputable def cycleExtremalNumber (L : Set ℕ) (n : ℕ) : ℕ :=
  (Finset.univ.filter fun G : SimpleGraph (Fin n) => ∀ k ∈ L, (cycleGraph k).Free G).sup
    fun G => G.edgeFinset.card

/-- The FC `erdos_573` statement, right-hand side verbatim. -/
def statement : Prop :=
    (fun n : ℕ ↦ (cycleExtremalNumber {3, 4} n : ℝ)) ~[atTop]
      fun n : ℕ ↦ ((n : ℝ) / 2) ^ (3 / 2 : ℝ)
-- ===== end verbatim =====

/-- The FC extremal number and the submission's are the same function. -/
theorem cycleExtremalNumber_eq (L : Set ℕ) (n : ℕ) :
    cycleExtremalNumber L n = Erdos573.cycleExtremalNumber L n := by
  -- Expected to close by `rfl` (same text, same `Classical` instances).
  -- Fallback if instance paths differ:
  --   classical
  --   unfold cycleExtremalNumber Erdos573.cycleExtremalNumber
  --   congr 1 <;> (try ext G) <;> (try simp only [Finset.mem_filter]) <;> (try congr) <;>
  --     exact Subsingleton.elim _ _
  rfl

theorem not_statement : ¬ statement := by
  unfold statement
  have h : (fun n : ℕ ↦ (cycleExtremalNumber {3, 4} n : ℝ)) =
      fun n : ℕ ↦ (Erdos573.cycleExtremalNumber {3, 4} n : ℝ) := by
    funext n
    rw [cycleExtremalNumber_eq]
  rw [h]
  exact Erdos573.erdos_573_disproved

/-- Sanity: the copied `{3, 4}` really is the set `{3, 4} : Set ℕ` (membership is exactly 3 or 4). -/
example (k : ℕ) : k ∈ ({3, 4} : Set ℕ) ↔ k = 3 ∨ k = 4 := by simp

/-- Sanity: `cycleGraph 3` is the triangle and `cycleGraph 4` has 4 edges (not degenerate). -/
example : (cycleGraph 3).Adj 0 1 ∧ (cycleGraph 3).Adj 1 2 ∧ (cycleGraph 3).Adj 2 0 := by decide
example : (cycleGraph 4).Adj 0 1 ∧ (cycleGraph 4).Adj 1 2 ∧ (cycleGraph 4).Adj 2 3 ∧
    (cycleGraph 4).Adj 3 0 ∧ ¬ (cycleGraph 4).Adj 0 2 := by decide

end FCcopy573

#print axioms FCcopy573.not_statement
```

## Files

All under `/home/exedev/MathDyad/subs-1209/R573/`:
- `scripts/exact_checks.py` → `logs/exact_checks.log`
- `scripts/gen573.c` (binary `scripts/gen573`), `scripts/sweep.sh` → `logs/sweep.log`
- `scripts/indep573.py` → `logs/indep_in.txt`, `logs/indep_out.txt`
- `dl_mathlib433/` (Mathlib v4.33.1 sources fetched for the diff)
- `dl_world/` (fc573.lean, teorth.yaml, hex.html, arXiv XML)
- `Bridge.lean`

**Budget:** about 45 tool calls. No sub-agents were spawned, nothing was written outside `R573/`, nothing was run in `L573/repo`, and erdosproblems.com was never fetched.