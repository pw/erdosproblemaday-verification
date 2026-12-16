cd /home/exedev/MathDyad/subs-1216/A/work/v2_main_computation/main_computation
for c in glue o3; do /home/exedev/.venv/bin/python -I code/external_check/recheck.py run $c --checker "drat-trim {cnf} {proof} -t 20000" --solver-cmd "/usr/bin/cadical --no-binary -q {cnf} {proof}" --workdir ../../xc/w1 --out ../../xc/out; done
/home/exedev/.venv/bin/python -I code/external_check/recheck.py run s2 --sample 3 --seed 1216 --checker "drat-trim {cnf} {proof} -t 20000" --solver-cmd "/usr/bin/cadical --no-binary -q {cnf} {proof}" --workdir ../../xc/w1 --out ../../xc/out
