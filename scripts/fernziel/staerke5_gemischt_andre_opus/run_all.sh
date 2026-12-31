#!/bin/sh
# Stärke 5, Ordnung 49: gemischter André-Abschluss (Dreizentrenschranke). POSIX sh, g++ (C++17), python3.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 HUP INT TERM
export PYTHONSAFEPATH=1 LC_ALL=C
unset PYTHONPATH
(cd "$HERE"; sha256sum -c --quiet SHA256SUMS)
g++ -O2 -std=c++17 -I"$HERE" "$HERE/tri.cpp" -o "$TMP/tri"
g++ -O2 -std=c++17 "$HERE/independent.cpp" -o "$TMP/independent"
python3 -I -B "$HERE/normmengen.py" > "$TMP/normmengen.txt"
python3 -I -B "$HERE/arith.py" > "$TMP/arith.txt"
("$TMP/independent" > "$TMP/independent.txt") & p0=$!
for c in 222 223 322 233 332 333; do
  a=$(echo $c | cut -c1); b=$(echo $c | cut -c2); d=$(echo $c | cut -c3)
  "$TMP/tri" "$a" "$b" "$d" > "$TMP/tri_$c.txt"
done
wait "$p0"
for f in normmengen arith independent tri_222 tri_223 tri_322 tri_233 tri_332 tri_333; do
  cmp "$TMP/$f.txt" "$HERE/ref/$f.txt"
done
# the two programs must agree on all category maxima for low-alternative triples
grep '^cat' "$TMP/tri_222.txt" > "$TMP/c1"; grep '^cat' "$TMP/independent.txt" > "$TMP/c2"; cmp "$TMP/c1" "$TMP/c2"
# main claim: every non-SSS triangle carries at most 8 common outer lines
for c in 222 223 322 233 332 333; do
  test "$(grep '^cat' "$TMP/tri_$c.txt" | grep -v '^cat SSS' | awk '{print $4}' | sort -n | tail -1)" -le 8
done
grep -E '^(cat|MAX)' "$TMP/tri_222.txt"
cat "$TMP/normmengen.txt" "$TMP/arith.txt"
echo "all checks OK"
