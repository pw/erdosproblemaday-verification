# Recompute the number of undecided pairs (r, t) in the repository's pending.csv for Erdős #612(ii).
# Each row: ranks r_min..r_max, and the undecided multipliers t as ranges/singletons; count_per_r is checked too.
# Run: python3 inventory_sum.py pending.csv
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
total, bad = 0, 0
for w in rows:
    if w['r_max_inclusive'] == 'infinity':
        assert int(w['count_per_r']) == 0; continue  # final empty range
    lo, hi = int(w['r_min']), int(w['r_max_inclusive'])
    ts = 0
    for tok in w['unevaluated_t_inclusive'].split():
        a, _, b = tok.partition('-')
        ts += (int(b) - int(a) + 1) if b else 1
    if w['unevaluated_t_inclusive'].strip() and ts != int(w['count_per_r']): bad += 1
    total += (hi - lo + 1) * int(w['count_per_r'])
print("rows", len(rows), "per-row t-count mismatches", bad)
print("total undecided pairs", total, "| repository states 576059456794168:", total == 576059456794168)
