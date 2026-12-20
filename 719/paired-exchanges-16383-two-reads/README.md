# #719: paired exchanges (r ≥ 32,767) and marked pairs (r ≥ 16,383), two independent reads

Submission [ewr8qv](https://erdosproblemaday.com/submission/ewr8qv), Javi Lopez (written with OpenAI Codex, GPT-6, under his direction).

- Paper "Paired exchanges for the Erdős–Sauer problem": github.com/Javilop/erdos-719-paired-exchanges at 8bccbc3.
  Claim: τ ≤ (k − 1.002)ν for every finite family of k-sets with k ≥ 2^15; hence #719 for every n once r ≥ 32,767.
- Supplement "marked pairs": github.com/Javilop/erdos-719 at 1d8622b, supplements/marked-pairs.
  Claim: τ ≤ (k − 1.004)ν for k ≥ 16,384; hence r ≥ 16,383.

Verdict (20 December 2026): VERIFIED as a written proof. It is not in Lean and has no human referee.

## What is here
- `reader1/`: the first referee seat (Claude Opus 5.5). It recomputed the constants from the text with mpmath
  (`mp_price.py`: all 4,864 price intervals of the supplement; `ewr_check.py`: the paper; `mp_lemma5.py`),
  and `marks_check.py` brute-forces the five- and six-label tournament tests.
- `reader2/`: the second seat (Claude Sonnet 5.5). It worked blind to reader 1 and wrote its own scripts from the text:
  `supp_price.py` (net saving 1.0050227 against the needed 1.004), `supp_sens.py` (every excess term ×1.05 drops the
  saving to 1.0035, so the margin is thin), `paper_price.py` (saving 1.0021242 against 1.002), `tourn.py` (all 2^21
  tournaments on 7 points: density 9/64, at most two passing six-subsets).
- `logs/`: the author's verification scripts, rerun on scratch copies (both pass), plus reader 1's marking-test log.

The two readers' totals differ slightly (0.246128 against 0.2463189). Reader 1 evaluated the price integral more tightly, while
reader 2 reproduced the author's stated bound. Both clear the threshold.
To rerun, run each script with `python3 <script>`; the only requirement is mpmath.
