# Erdős #604 — supplement to submission h4zaos (JOrmazabal)

Published with the submitter's permission (see AUTHOR_PERMISSION.txt), as sent on 27 December 2026.

- `H4ZAOS-DETAILS-604-EN.pdf` / `.tex` — "Five details for the review of h4zaos": eight pages expanding the five
  steps our review had read without re-deriving (JOrmazabal with OpenAI Codex).
- `H4ZAOS-CHECKS-604-EN.txt` — a checking package as a patch (four Python scripts and 28 SMT-LIB inputs); apply it
  with `git apply` in an empty directory and run as section 8 of the supplement says.

Our reading of the supplement and our rerun of the package (pinned numpy 2.4.6, z3-solver 5.5.0.0, cvc5 1.5.0: all
four scripts pass, 10 implications unsat and 4 controls sat on both solvers, 28/28 SMT files parsed by us, two
weakened copies sat as required) are in the dated update on https://erdosproblemaday.com/submission/h4zaos .
The verdict on h4zaos stays PARTIAL.
