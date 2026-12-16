cd /home/exedev/MathDyad/subs-1216/A/work/v2_main_computation/main_computation
/home/exedev/.venv/bin/python -I code/external_check/recheck.py run r14 --sample 2 --seed 1216 --checker "drat-trim {cnf} {proof} -t 20000" --solver-cmd "/usr/bin/cadical --no-binary -q {cnf} {proof}" --workdir ../../xc/w2 --out ../../xc/out
/home/exedev/.venv/bin/python -I code/external_check/recheck.py run r12 --sample 2 --seed 1216 --checker "drat-trim {cnf} {proof} -t 20000" --solver-cmd "/usr/bin/cadical --no-binary -q {cnf} {proof}" --workdir ../../xc/w2 --out ../../xc/out
