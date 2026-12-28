#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 1 2 15
python3 geometry.py > "$tmp/geometry.txt"
cmp ref/geometry.txt "$tmp/geometry.txt"
g++ -O3 -std=c++17 check.cpp -o "$tmp/check"
"$tmp/check" > "$tmp/sample.txt"
cmp ref/sample.txt "$tmp/sample.txt"
echo "A: Rahmen, Register, G-Stichprobe: Referenzvergleich OK"
g++ -O3 -std=c++17 fullcert.cpp -o "$tmp/fullcert"
nproc=${NPROC:-2}
case "$nproc" in 1|2|3|4|5|6) ;; *) echo 'NPROC must be 1..6' >&2; exit 2;; esac
i=0
while [ "$i" -lt 6 ]; do
  pids=""
  j=0
  while [ "$j" -lt "$nproc" ] && [ "$i" -lt 6 ]; do
    "$tmp/fullcert" all "$i" 6 > "$tmp/fullcert.$i" &
    pids="$pids $!"
    i=$((i+1))
    j=$((j+1))
  done
  for pid in $pids; do wait "$pid"; done
done
for i in 0 1 2 3 4 5; do cmp "ref/fullcert.$i" "$tmp/fullcert.$i"; done
python3 summarize.py "$tmp"/fullcert.[0-5] > "$tmp/all-summary.txt"
cmp ref/all-summary.txt "$tmp/all-summary.txt"
cat "$tmp/all-summary.txt"
echo "A: voller G-Lauf: Referenzvergleich OK"
