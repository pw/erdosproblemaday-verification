# A) #1173: Alex Gomez & Divij Motwani (sub bax3ge)

## 1. Verdict: **VERIFIED**
The negative answer is correct. I checked the mathematics by hand. Their Lean proof compiles on our v4.33.1 workspace after a one-identifier edit. It also compiles against Formal Conjectures' own definitions (FC 9097e2f), using only the axioms `propext`, `Classical.choice` and `Quot.sound`.

## 2. What I checked and how
**Paper** (pdftotext output at `L/work/paper.txt`). Write μ = ℵ_ω and λ = ℵ_{ω+1}, and assume ◇_λ with guessing sets A_δ. The construction:
- Fix distinct branches b_α : ω → μ for α < λ. König gives μ^ℵ0 > μ, so there are at least λ of them, with no extra hypothesis.
- Write each α as an increasing union a_{α,0} ⊆ a_{α,1} ⊆ … with |a_{α,n}| ≤ ℵ_n.
- For δ < α, let ℓ = ℓ_α(δ) be the least n with δ ∈ a_{α,n}. Let T(α,δ) be the set of x ∈ A_δ whose branch agrees with b_α below ℓ.
- f(α) is the set of points min T(α,δ), over all δ < α where T(α,δ) is nonempty.

The three lemmas:
- **Lemma 4** (f(α) ⊆ α and |f(α)| ≤ μ) is immediate.
- **Lemma 5** (small intersections) is correct. Let k be a place where b_α and b_β differ. A point of f(α) ∩ f(β) coming from "deep" indices on both sides would agree with both branches at k, which is impossible. So f(α) ∩ f(β) sits inside the images of a_{α,k} and a_{β,k}, which together have fewer than ℵ_ω points.
- **Lemma 6** (no free set of size λ) is correct, including the claim inside it. The pigeonhole is over finite sequences from ω_ω: there are only μ < λ of them, and λ is regular. Then you pick δ < δ′ in the big fibre with α_δ < δ′. Then α_δ ∈ Y ∩ δ′, and its branch agrees with b_{α_{δ′}} below n_{δ′}, which contradicts the choice of n_{δ′}.

Where the hypotheses enter:
- **2^{ℵ_ω} = ℵ_{ω+1}** is used only to get ◇_{ℵ_{ω+1}}. This is Shelah 2010; in the Lean it appears through `aleph_succ_power_le`, i.e. ℵ_{ω+1}^{≤ℵ_ω} = ℵ_{ω+1}.
- **Cofinality ω of ℵ_ω** is used three times: for the filtration into countably many pieces of size below ℵ_ω (Lean `emb`/`level`), for König, and for the bound in Lemma 5.

**Lean port.** `Sol1173_asis.lean` gives exactly one error, at line 265 (`dite_eq_left` does not exist in Mathlib v4.33.1); `asis.log` then shows `sorryAx` only because of that error. The only proof edit, in `Sol1173_port.lean`, is `(dite_eq_left hx)` → `(dif_pos hx)` (same meaning: `dite c t e = t hx`). I also appended `#print axioms`. The `module` / `public import Mathlib` / `@[expose] public section` header works unchanged on v4.33.1. Result in `port.log`: `'Erdos1173.under_GCH' depends on axioms: [propext, Classical.choice, Quot.sound]`, compiled in 26 s.

**Statement check.**
- FC's 1173 olean is not built in the workspace. I compiled FC's own, unmodified `FormalConjectures/ErdosProblems/1173.lean` into `L/olean/` (`lake env lean -R /tmp/e1130/fc -o …`).
- `Bridge1173.lean` imports `FormalConjectures.ErdosProblems.«1173»`, drops the submitters' copied definitions, and runs their proof body unchanged on FC's own `IsSetMapping`, `IsFreeSet` and `Cardinal.GCH`.
- It proves three theorems, each with only the three standard axioms (`bridge.log`):
  - `seatL_fc_iff_not_GCH : (type_of% @Erdos1173.erdos_1173) ↔ ¬ Cardinal.GCH`
  - `seatL_negative_answer : GCH → ¬ ∀ f, IsSetMapping f → ∃ Y, IsFreeSet f Y ∧ #Y = ℵ_(ω+1)`
  - `seatL_fc_statement_false_given_GCH`
- Universe check: both `erdos_1173` and `under_GCH` are polymorphic in one universe, with GCH at universe 0. The `pp.universes` printouts match symbol for symbol apart from the ¬.

**Negative controls** (`Controls1173.lean`, `controls.log`). All four fail with "Type mismatch" at lines 422, 427, 432 and 437, while the bridge theorems in the same file still pass:
- NC1: claim FC's positive statement from their proof.
- NC2: drop the GCH hypothesis.
- NC3: ask for a free set of size ℵ_ω instead of ℵ_{ω+1}.
- NC4: assume CH instead of GCH.

**Challenge.lean and comparator.json.**
- The definitions in `Challenge.lean` are byte-identical to FC 9097e2f (`DEFS_IDENTICAL`). The GCH definition is identical to `FormalConjecturesForMathlib/.../ContinuumHypothesis.lean`.
- Challenge's theorem is deliberately the negation `GCH → ¬ ∀ f …`, not FC's text, which asserts the positive answer.
- `comparator.json` names `Erdos1173.under_GCH` and permits only the three standard axioms.
- `Solution.lean` at e473185 is identical to cb696ea, the Palomar commit.
- A grep for `axiom|sorry|native_decide|implemented_by|extern|unsafe|set_option|macro|elab|#eval` in Solution.lean finds nothing.
- I did not open the Palomar entry itself (unchecked).

## 3. Objections
1. "listed as open … in Komjáth's 2025 survey (Problem 35)". I could not read the Bulletin of Symbolic Logic text. A secondary summary agrees it is listed open, with a positive result of Shelah for *regular* κ attached to Problem 36. I did not read the classical set-mapping literature (Hajnal–Máté 1975, Komjáth's set-mapping papers) in full: **GAP (novelty only, not correctness)**.
2. PR #9295 rewrites the theorem as `GCH → ¬ ∀ f, …`. This shape is right: I proved FC's current text is equivalent to ¬GCH. An `answer(False) ↔ (GCH → …)` form would be wrong, because it asserts GCH. This is a convention point for maintainers: **COSMETIC**.
3. Their proof sits on a release candidate, v4.35.0-rc2, and has one identifier of version drift. This does not matter for FC, where the theorem stays `sorry` with a link: **COSMETIC**.
4. The abstract says "Assuming GCH", while Theorem 1 uses only 2^{ℵ_ω} = ℵ_{ω+1}. They say so themselves: **COSMETIC**.
5. Hostile reading check. The literal statement (pairwise intersections each below ℵ_ω) gets the answer **no** (this paper). A uniform bound ν < ℵ_ω on some ℵ_{ω+1}-sized subfamily gives a free set under GCH (our July Theorem 2, which rests on Soukup's Thm 3.4). So the answer does not flip under the stated reading. The variant with |f(α)| < ℵ_ω is not the stated problem; I did not check it.

## 4. Novelty and world (searched 2026-12-05)
- **PR #9295**: OPEN, review required, no comments or reviews. It closes their issue #9292 (06:43Z). Their PR #9293 (06:48Z) was closed and replaced by #9295.
- **FC issues/PRs**: otherwise only #1996 (formalization request, Feb 2026), #3794 (statement, Apr 2026) and #4195 (GCH definitions).
- **GitHub code search `erdos_1173`**: 18 hits, all statement mirrors or trackers. rjwalters/lean-genius has the problem at phase OBSERVE with 0 attempts. No proofs.
- **teorth/erdosproblems** problems.yaml: state "open", last updated 2026-01-23.
- **arXiv API** (abstracts with "set mapping" or "free set" in math.LO, and Erdős AND Hajnal in math.LO, newest first): nothing on this object in the last 90 days. 2605.03523 (barriers) and 2502.16625 (a different Erdős–Hajnal partition relation at ℵ_{ω+1}) are unrelated.
- **DataCite**: 6 Zenodo records by Yi Yu, all 2026-12-01 (e.g. 10.5281/zenodo.24731441). They give necessary conditions only and state explicitly that the problem "remains open".
- **Web search**: no resolution found.

So, as far as I can find, the negative answer is new and is the submitters' own work. Prior inputs: Shelah, *Diamonds* (2010), whose needed case they formalized, and König. Our July wave was PARTIAL. It proved the uniform-bound theorem and said a counterexample would need κ full-sized rows, κ popular points and unbounded intersections on every κ-subfamily. Their f has exactly that shape.

What we add: a check of their proof against FC's actual definitions, a Lean proof that FC's current statement is equivalent to ¬GCH, and the sharp contrast with our July theorem (uniform bound → yes; non-uniform → no).

## 5. Reply draft
Dear Alex and Divij, thank you for sending this. We checked the construction by hand and agree with it: ◇ on ℵ_{ω+1} together with branch-coded filtrations gives a set mapping with intersections below ℵ_ω, and every set of size ℵ_{ω+1} contains x < α with x ∈ f(α). We compiled your Solution.lean on Lean/Mathlib v4.33.1. It needed one change, `dite_eq_left hx` → `dif_pos hx`, and the axioms are only propext, Classical.choice and Quot.sound. We then ran your proof directly on Formal Conjectures' own definitions, not the copies. It proves the FC conclusion's negation under GCH, and we also checked in Lean that FC's current `erdos_1173` is equivalent to ¬GCH. Four deliberately wrong variants (flipped answer, GCH dropped, wrong free-set size, CH in place of GCH) are all rejected. We could not read Komjáth's 2025 survey in full, and we found no earlier resolution on arXiv, Zenodo/DataCite or GitHub. Our own July note had shown that under GCH a *uniform* intersection bound below ℵ_ω forces a free set, so your example shows that the boundary is sharp. The one thing that would help further is a sentence in the paper citing what Komjáth's list says about Problem 35 (and Shelah's regular-κ result), so readers can see the contrast with the regular case. We will publish this as verified.

## 6. Public review paragraph
Gomez and Motwani answer Erdős–Hajnal Problem 1173 in the negative. Assume only 2^{ℵ_ω} = ℵ_{ω+1}, which GCH implies. Shelah's theorem then gives the diamond principle on ℵ_{ω+1}. They combine it with ℵ_{ω+1} distinct ω-branches through the tree of finite sequences from ℵ_ω, which exist by König's theorem. The resulting set mapping has images of size at most ℵ_ω and pairwise intersections below ℵ_ω, but no free set of size ℵ_{ω+1}. The intersections stay small because two points whose branches split at level k can share only images coming from the first k pieces of a countable filtration. Large free sets fail because the diamond guesses every candidate set on a stationary set, and a pigeonhole over finite sequences then places a guessed point inside some image. We checked the argument by hand. We recompiled their Lean proof (which includes the needed case of Shelah's theorem) on Mathlib v4.33.1 with one renamed lemma, and ran it directly on the Formal Conjectures definitions, using only the standard axioms. We also proved in Lean that the current Formal Conjectures statement is equivalent to the negation of GCH. Together with our July observation that a uniform intersection bound below ℵ_ω forces a free set under GCH, this locates the boundary of the problem exactly.

---

# B) #272: Joshua Bie (sub dhfyq7): t(13) = 82, t(14) = 95
