#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$here"
export PYTHONPATH="$here${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
NPROC=${NPROC:-4}
start=$(date +%s)
# native SIMD accelerates F49 elimination; scalar branch works when AVX2 is unavailable.
${CXX:-c++} -O3 -march=native -std=c++17 -fopenmp rankcaps.cpp -o "$work/rankcaps"
python3 geometry.py > "$work/geometry.txt"
python3 curve_check.py > "$work/curve_check.txt"
python3 profiles.py > "$work/profiles.txt"
for h in 0 1 2; do
  "$work/rankcaps" "$h" "$NPROC" > "$work/raw$h.txt" 2> "$work/log$h.txt"
  grep '^REST ' "$work/raw$h.txt" | sort -k3,3n > "$work/h$h.txt" || :
  grep '^TOTAL ' "$work/raw$h.txt" >> "$work/h$h.txt"
  grep '^enum ' "$work/log$h.txt" > "$work/enum$h.txt"
  "$work/rankcaps" "$h" "$NPROC" -1 > "$work/sample$h.txt" 2> /dev/null
 done
python3 samplecheck.py "$work" > "$work/samplecheck.txt"
python3 kernel.py "$work/h1.txt" 5 > "$work/h1kernel.txt"
grep '^REST ' "$work/h2.txt" > "$work/h2only.txt"
split -l 105 "$work/h2only.txt" "$work/part."
pids=''
if [ "$NPROC" -ge 4 ]; then
 for f in "$work"/part.??; do python3 kernel.py "$f" 5 > "$f.out" & pids="$pids $!"; done
 for pid in $pids; do wait "$pid"; done
else
 for f in "$work"/part.??; do python3 kernel.py "$f" 5 > "$f.out"; done
fi
python3 finalcheck.py "$work" > "$work/final.txt"
for f in geometry.txt curve_check.txt profiles.txt enum0.txt enum1.txt enum2.txt h0.txt h1.txt h2.txt sample0.txt sample1.txt sample2.txt samplecheck.txt h1kernel.txt part.aa.out part.ab.out part.ac.out part.ad.out final.txt; do
 if [ "${RECORD_REFERENCE:-0}" = 1 ]; then cp "$work/$f" "$here/ref/$f"; else diff -u "$here/ref/$f" "$work/$f"; fi
done
cat "$work/final.txt"
printf 'Referenzvergleich: %s. Wandzeit %s s\n' "$(if [ "${RECORD_REFERENCE:-0}" = 1 ]; then echo aufgezeichnet; else echo OK; fi)" "$(($(date +%s)-start))"
