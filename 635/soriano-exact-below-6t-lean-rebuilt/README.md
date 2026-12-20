# #635: the exact maximum for N < 6t (Juan Soriano), rebuilt

Submission [mpmst4](https://erdosproblemaday.com/submission/mpmst4). The Lean project is github.com/juankysoriano/erdos-635-thresholds
at 9910068 (Lean 4.34.1, Mathlib d13f23b). The author's README says he led the project and that OpenAI Codex (GPT-6) developed
the arguments, the formalization, the code and the text.

Claim: for t ≥ 1 and 0 ≤ N < 6t, M(t,N) = ⌈N/2⌉ + min(⌊N/2⌋, t−1) + C(2,8) − C(8,40) − Q(6,32) − Q(90,512). Here C(a,b) counts
the integers in [t/a, N/b], and Q(a,b) counts those of them divisible by neither 4 nor 5. Example: M(90,512) = 363.

Checked here on 20 December 2026:
- `lake build` from source: 836 jobs, no errors (the build lines in `logs/run635.log` come from the seat's build log).
- `#print axioms` for closed_form, threshold_identity, split_free, outside_bound and sharp_example: only propext,
  Classical.choice and Quot.sound (`logs/run635.log`). No sorry, axiom, native_decide, implemented_by, extern or unsafe
  in the sources.
- `lake env leanchecker --fresh -v Audit` exits 0 and its log (`logs/lc635.log`) contains no error line. The
  "MEMGUARD done rc=1" at the end of run635.log is the script's closing `grep -c` finding zero error lines.
- `bridge/Bridge635.lean` copies Formal Conjectures' `Erdos635.IsAdmissible` and `maxCard` verbatim (FC e688457), proves
  that FC's maxCard equals his, and restates the closed form for FC's own function on N < 6t. It uses only the standard axioms
  (`logs/bridge635.log`; the first attempt in run635.log failed on a typo of ours and was rerun).
- `bridge/Neg635.lean` holds controls that must fail, and do: a claim of 364 at (90,512), and the closed form at (1,20) (N ≥ 6t).
- `solver/mis635.py` is an independent check by a different route: exact maximum independent sets of the forbidden-pair graph with
  OR-tools CP-SAT. Every returned set is re-checked against the definition. It agrees with the closed form on all 14,910 pairs
  with t ≤ 70 and N < 6t, on all 10,395 pairs with 71 ≤ t ≤ 160 and 5t ≤ N < 6t, and at (90,512) = 363
  (`solver/mis_*.log`). Dropping the Q(90,512) term gives 364 there, which is the negative control.
Not checked: Note II (the uniform asymptotic for moving thresholds), which is a written argument.
