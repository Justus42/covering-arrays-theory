#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 HUP INT TERM
export PYTHONSAFEPATH=1 LC_ALL=C
unset PYTHONPATH
(cd "$HERE"; sha256sum -c SHA256SUMS >/dev/null)
g++ -O3 -std=c++17 "$HERE/arc.cpp" -o "$TMP/arc"
g++ -O3 -std=c++17 "$HERE/independent.cpp" -o "$TMP/independent"
("$TMP/arc" 3 > "$TMP/arc.txt") & a=$!
("$TMP/independent" > "$TMP/independent.txt") & b=$!
wait "$a";wait "$b"
cmp "$TMP/arc.txt" "$HERE/ref/arc.txt"
cmp "$TMP/independent.txt" "$HERE/ref/independent.txt"
grep '^LEAF' "$TMP/arc.txt" | sort > "$TMP/a"
grep '^LEAF' "$TMP/independent.txt" | sort > "$TMP/b"
cmp "$TMP/a" "$TMP/b"
test "$(wc -l < "$TMP/a")" -eq 8
test "$(grep -c 'ext 3 ' "$TMP/a")" -eq 8
python3 -I -B "$HERE/normalforms.py" "$TMP/arc.txt" > "$TMP/normalforms.txt"
cmp "$TMP/normalforms.txt" "$HERE/ref/normalforms.txt"
python3 -I -B "$HERE/arith.py" > "$TMP/arith.txt"
cmp "$TMP/arith.txt" "$HERE/ref/arith.txt"
cat "$TMP/normalforms.txt" "$TMP/arith.txt"
echo "all checks OK"
