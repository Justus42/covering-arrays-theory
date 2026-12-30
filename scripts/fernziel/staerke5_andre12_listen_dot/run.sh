#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
work=$(mktemp -d "${TMPDIR:-/tmp}/andre-list.XXXXXX")
trap 'rm -rf "$work"' EXIT HUP INT TERM
CXX=${CXX:-g++}
JOBS=${JOBS:-6}
case "$JOBS" in ''|*[!0-9]*|0) echo 'JOBS must be positive integer' >&2; exit 2;; esac
for p in listtest rawinput; do "$CXX" -std=c++17 -O3 "$base/$p.cpp" -o "$work/$p"; done
cd "$work"
export PYTHONSAFEPATH=1
run(){ n=$1; shift; "$@" > "$n.txt"; cmp "$n.txt" "$base/ref/$n.txt" || { echo "REFERENCE MISMATCH $n" >&2; return 1; }; printf '%s: OK\n' "$n"; }
pids=''; active=0
wait_batch(){ status=0; for pid in $pids; do wait "$pid" || status=1; done; pids='';active=0;[ "$status" = 0 ]; }
launch(){ (run "$@") & pids="$pids $!";active=$((active+1));if [ "$active" -ge "$JOBS" ]; then wait_batch; fi; }
run control ./listtest control
run audit python3 "$base/audit.py"
run mini ./listtest prefix 0 1 10 11 0 0 1
run rawmini ./rawinput mini.txt
if [ "${QUICK:-0}" = 1 ]; then
 run s0 ./listtest sample 0 10000 100
 run local0 ./listtest local 0 1000
 echo 'QUICK comparison OK (not full search)';exit 0
fi
for i in 0 1 2 3 4 5 6 7 8; do launch "s$i" ./listtest sample "$i" 10000 100;launch "local$i" ./listtest local "$i" 1000;done
wait_batch
for i in 0 1 2 3 4 5 6 7 8; do launch "base9_$i" ./listtest prefix "$i" 2 9 11 0 0 1;launch "p9_$i" ./listtest prefix "$i" 2 9 11 1 0 1;launch "look9_$i" ./listtest prefix "$i" 2 9 11 3 0 1;launch "look38_$i" ./listtest prefix "$i" 1 8 11 4 0 1;launch "struct_$i" ./listtest struct "$i" 9 11 0 1;done
wait_batch
for i in 0 1 2 3 4 5 6 7 8; do launch "raw9_$i" ./rawinput "p9_$i.txt";launch "raw38_$i" ./rawinput "look38_$i.txt";launch "rawstruct_$i" ./rawinput "struct_$i.txt";done
wait_batch
for m in 0 1 5 7 8; do for i in 0 1 2 3 4 5 6 7 8; do launch "plane${m}_$i" ./listtest planar "$m" "$i" 9 6 0;done;done
wait_batch
run summary python3 "$base/summarize_new.py" "$work"
echo 'Full reference comparison OK'
