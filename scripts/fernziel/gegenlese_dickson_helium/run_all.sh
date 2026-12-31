#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$HERE/../../.." && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 HUP INT TERM
export PYTHONSAFEPATH=1 LC_ALL=C
unset PYTHONPATH

(cd "$HERE" && sha256sum -c SHA256SUMS >/dev/null)

CXX=${CXX:-g++}
"$CXX" -O3 -std=c++17 "$HERE/helium_h15.cpp" -o "$TMP/helium_h15"
"$CXX" -O3 -std=c++17 "$HERE/helium_dl_sample.cpp" -o "$TMP/helium_dl_sample"

{
    python3 -I -B "$HERE/helium_dickson_checks.py"
    "$TMP/helium_h15"
    "$TMP/helium_dl_sample" 10 0
} > "$TMP/out.txt"

cmp "$TMP/out.txt" "$HERE/ref.txt"

# Cross-check all 8 H15 leaves byte-for-byte against Dot's two reference outputs.
grep '^LEAF' "$TMP/out.txt" | sort > "$TMP/h_leaves"
grep '^LEAF' "$REPO_ROOT/scripts/fernziel/staerke5_dickson15_dot/ref/arc.txt" | sort > "$TMP/dot_arc_leaves"
grep '^LEAF' "$REPO_ROOT/scripts/fernziel/staerke5_dickson15_dot/ref/independent.txt" | sort > "$TMP/dot_ind_leaves"
cmp "$TMP/h_leaves" "$TMP/dot_arc_leaves"
cmp "$TMP/h_leaves" "$TMP/dot_ind_leaves"

echo "HELIUM DICKSON REVIEW: ALL CHECKS OK"
