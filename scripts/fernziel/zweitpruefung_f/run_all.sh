#!/usr/bin/env bash
# Reproduce the F1/F3/F4-A second check. Needs gcc, python3, and
#   KISSAT    = kissat binary (used: arminbiere/kissat 33c079a7, version 4.0.5)
#   DRATTRIM  = drat-trim binary (used: marijnheule/drat-trim 2e3b2dc0)
#   WORK      = scratch directory for CNFs, proofs (several hundred MB)
set -u
HERE=$(cd "$(dirname "$0")" && pwd); cd "$HERE"
: "${KISSAT:?}" "${DRATTRIM:?}" "${WORK:?}"
mkdir -p "$WORK" logs
t() { local s=$(date +%s.%N); "$@"; local r=$?; echo "wall_s=$(echo "$(date +%s.%N) - $s" | bc) exit=$r" >&2; return $r; }
# F1
gcc -O2 -std=c11 -o "$WORK/f1_scan" f1_scan.c
for k in 3 4 5 6 7 8; do t "$WORK/f1_scan" 100000 $k $k > logs/f1_k$k.raw.txt; done
t "$WORK/f1_scan" 100000 3 3 1 > logs/f1_k3_relaxedcap.raw.txt
python3 f1_crosscheck.py > logs/f1_crosscheck.raw.txt
# F3
unsat() { # name
  t "$KISSAT" "$WORK/$1.cnf" "$WORK/$1.drat" --no-binary > "$WORK/$1.out"
  t "$DRATTRIM" "$WORK/$1.cnf" "$WORK/$1.drat" -t 1800 > "$WORK/$1.dratcheck"; grep -a VERIFIED "$WORK/$1.dratcheck"
}
sat() { t "$KISSAT" -q "$WORK/$1.cnf" > "$WORK/$1.out"; }
python3 f3_gen.py 3 6 "$WORK/f3_q3_cap6.cnf";  sat f3_q3_cap6;  python3 f3_check.py 3 "$WORK/f3_q3_cap6.cnf.map" "$WORK/f3_q3_cap6.out"
python3 f3_gen.py 3 5 "$WORK/f3_q3_cap5.cnf";  unsat f3_q3_cap5
python3 f3_gen.py 4 24 "$WORK/f3_q4_cap24.cnf"; sat f3_q4_cap24; python3 f3_check.py 4 "$WORK/f3_q4_cap24.cnf.map" "$WORK/f3_q4_cap24.out"
python3 f3_gen.py 4 23 "$WORK/f3_q4_cap23.cnf"; unsat f3_q4_cap23
# F4-A
python3 f4a_gen.py 33 "$WORK/f4a_N33.cnf"; sat f4a_N33; python3 f4a_check.py model "$WORK/f4a_N33.out"
python3 f4a_gen.py 33 "$WORK/f4a_N33_nosym.cnf" --nosym
for N in 27 28 29 30 31 32 34 35; do python3 f4a_gen.py $N "$WORK/f4a_N$N.cnf"; unsat f4a_N$N; done
for N in 34 35; do python3 f4a_gen.py $N "$WORK/f4a_N${N}_nosym.cnf" --nosym; unsat f4a_N${N}_nosym; done
python3 f4a_check.py words data/f4a_W1_chatgpt.txt; python3 f4a_check.py words data/f4a_W2_chatgpt.txt
python3 f4a_check.py catools CA_33_3_6_3_catools_0030f9b.txt
# controls (needs f3_q3_cap6, f3_q4_cap24, f4a_N33_nosym CNFs above)
python3 controls.py "$WORK" "$KISSAT"
