#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
work=$(mktemp -d "${TMPDIR:-/tmp}/andre12.XXXXXX")
trap 'rm -rf "$work"' EXIT HUP INT TERM
CXX=${CXX:-g++}
JOBS=${JOBS:-4}
case "$JOBS" in ''|*[!0-9]*|0) echo 'JOBS must be positive integer' >&2; exit 2;; esac
for p in count prefix search controls sample diagnose; do
  "$CXX" -std=c++17 -O3 "$base/$p.cpp" -o "$work/$p"
done
cd "$work"
check() { cmp "$1.txt" "$base/ref/$1.txt" || { echo "REFERENCE MISMATCH $1" >&2; return 1; }; printf '%s: OK\n' "$1"; }
run() { name=$1; shift; "$@" > "$name.txt"; check "$name"; }
# First run independent inputs and the small complete and negative controls.
run count ./count
run prefix ./prefix
run controls ./controls
run verify python3 "$base/verify.py"
run planar ./search -1 0
run near ./search -1 1
run sample ./sample
run diagnose ./diagnose
run rawpair python3 "$base/rawpair.py"
if [ "${QUICK:-0}" = 1 ]; then
  echo 'QUICK reference comparison: OK (not full run)'
  exit 0
fi
# Retain known caps as such, compare their exact visit counts and frontiers.
run arb0 ./search 0 2 1000000 1000000
run mix0 ./search 0 3 1000000 2000000
# POSIX batching. No background failure is ignored.
pids=''; active=0
wait_batch() {
  status=0
  for pid in $pids; do wait "$pid" || status=1; done
  pids=''; active=0
  [ "$status" = 0 ]
}
launch() {
  (run "$@") &
  pids="$pids $!"; active=$((active+1))
  if [ "$active" -ge "$JOBS" ]; then wait_batch; fi
}
for i in 2 3 4 6; do launch "two$i" ./search "$i" 4; done
for i in 0 1 5 7 8; do launch "five$i" ./search "$i" 6; done
for i in 0 1 5 7 8; do launch "both$i" ./search "$i" 5; done
for i in 2 3 4 6; do launch "both68_$i" ./search "$i" 7; done
wait_batch
run summary python3 "$base/summarize.py"
echo 'Full reference comparison: OK'
