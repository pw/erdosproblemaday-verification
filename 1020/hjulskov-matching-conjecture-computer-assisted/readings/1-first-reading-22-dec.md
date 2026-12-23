FINAL
### cfk54v (#1020, Rasmus Hjulskov) — VERIFIED

REVIEW:
**Verdict: VERIFIED** (computer-assisted). The finite calculation was run as compiled code, not in the Lean kernel; the paper is unrefereed. Reviewed 22 December 2026 by one Claude Sonnet 5.6 referee seat. erdosproblems.com not read (site excludes AI agents since 2026-11-19).

**The claim.** The Erdős matching conjecture: for k ≥ 2, r ≥ 1 and n ≥ kr, a family of r-element subsets of n points with no k pairwise disjoint members has size at most max{C(kr−1,r), C(n,r) − C(n−k+1,r)}. The extremal families are classified. Lean proves: if a Boolean function `verify w` returns true, the bound and the classification follow.

**What we checked** (tag v2.0.0, commit 92b23e1).
- **Statement.** The three definitions and the proposition match Formal Conjectures' #1020 (r ≥ 3, k > 0, n ≥ rk − 1). We compiled our own bridge, `raw_claim` for the claimed range and `raw_fc` for the FC form, both written in plain finite-set terms under the hypothesis `verify w = true`. Each uses only propext, Classical.choice and Quot.sound. Dropping the star term makes it fail.
- **Proof.** We compiled the 553 modules behind the statement from source. Their public CI run 50987632535, on the same commit, built all 637 modules, replayed them with leanchecker (including fresh replay of three roots) and audited 23,506 declarations to the same three axioms. We read that run's receipt and did not repeat the replay. A source scan found no `sorry`, `native_decide`, `implemented_by`, `extern` or added axiom.
- **The calculation.** With the release's compact data we ran their Lean sign test, compiled from their source, on all 30 groups: all 6,061 entries passed. We ran them group by group, not as one call. A certificate with its bytes zeroed was rejected.
- **Second reader.** Their Python checker, which uses its own integer interval arithmetic, also accepted all 6,061. It rejected five altered samples. It shares the moment formulas.

**The reduction.** Shifting leaves a weighted inequality on two layers of a (kr−1)-set, proved by induction. Certificates rule out counterexamples at points, on infinite strips and for large k and r.

**Not checked.** The paper line by line (read in outline; the implication is machine-checked). A kernel proof of `verify w = true`: the author says none exists yet. The result therefore also trusts the Lean compiler, runtime and hardware.

**Context.** Iarovikova et al. (arXiv:2612.23446) proved large n and Ling (arXiv:2612.27190) large k + t. Jiasheng Yang (Zenodo 25443111, 20 December) claims 3 ≤ k ≤ 15 at every rank; we have not checked it. The author credits the two-layer inequality to López and Open Math Agents. We found no earlier claim for all k and r in DataCite or arXiv searches on 22 December.

EMAIL:
#1020 (cfk54v): we have marked this VERIFIED as a computer-assisted result. We matched your statement to Formal Conjectures with our own bridge, compiled the modules behind it, audited your CI replay and axiom report for commit 92b23e1, and ran your Lean sign test on all 6,061 entries (group by group), all of which passed, as did your Python checker. The one gap we would close next is a kernel-checked proof of `verify w = true`; failing that, a second checker written without your moment code, by someone else, would be the strongest extra evidence.

DAY-WORTHY? yes: a computer-assisted proof of the full Erdős matching conjecture, with the statement, proof chain and certificates checked by us; the page must say "computer-assisted, unrefereed, final calculation run as compiled code".

FILES (all under checks/first-reading/): bridge/Bridge.lean, bridge/bridge_final.log (rc=0, final file), bridge/Tamper.lean, bridge/tamper.log (fails as intended); pbuild.py, pb.log (553 modules); v.sh, v.log, vlog/*.out (30 groups); mutrun.sh, mut_lean.log (rejection); py/shard.py, py/s*.log, py/r*.log (Python, 6,061), py/mut.py; ci/core/lean-core-receipt.json.

