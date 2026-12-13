# #373 — Mark Prizmic's composition (Luca 2007 + OpenAI's abc), rebuilt (13 Dec 2026)

Page: https://erdosproblemaday.com/day/373-abc-in-lean-factorial-products-rebuilt
Source: github.com/markprizmic1-source/erdos373-lean at 95789428061ba23a3fcda5509c0dbede0acbbc17 (Lean 4.36.0; OpenAI library ported: 549/585 files unchanged, 36 patched, ABC/Main unchanged).
- port_vs_upstream.tsv — OUR check of that claim: git blob hash of each of the 585 OAI files in the port vs openai/math at 0a7d702 (path, port hash, upstream hash). 549 identical; the 36 that differ are exactly the files in PORTING.patch (modified.txt).

- build.sh, steps.tsv, build.log — cache + `lake build`: 19,279 jobs, no errors.
- Ax373.lean, axioms.log — `Erdos373.erdos_373 : Erdos373.S.Finite`, axioms propext, Classical.choice, Quot.sound.
- Compose373FC.lean + .log — Formal Conjectures' S copied verbatim (373.lean at 9c07ad1); `FC373.erdos_373 : S.Finite`, standard axioms.
- Ctl373FC.lean + .log — control: the condition n−1 > a1 removed; rejected.
- backport_Compose373.lean, backport_attempt_build.log — attempt to build Prizmic's Luca formalization under OpenAI's own Lean 4.34.1 / Mathlib d13f23b: fails on Nat.isEquivalent_primeCounting and Nat.eventually_exists_prime_mem_Ioc_sub (newer Mathlib).
