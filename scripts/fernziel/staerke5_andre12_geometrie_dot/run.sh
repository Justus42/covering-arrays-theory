#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d "${TMPDIR:-/tmp}/andre-geo.XXXXXX")
trap 'rm -rf "$w"' 0 HUP INT TERM
cp "$base"/*.cpp "$base"/*.py "$base"/roots.txt "$w/"
cd "$w"
export PYTHONSAFEPATH=1
CXX=${CXX:-g++}
"$CXX" -O3 -std=c++17 geo.cpp -o geo
"$CXX" -O3 -std=c++17 quad.cpp -o quad
./geo control > control.txt
cmp control.txt "$base/ref/control.txt"
./geo > ref.txt
cmp ref.txt "$base/ref/ref.txt"
./quad > quad.txt
cmp quad.txt "$base/ref/quad.txt"
python3 auditgeo.py > audit.txt
cmp audit.txt "$base/ref/audit.txt"
grep -E '^(FAMILY|BOUND)' quad.txt > quad.bounds
grep -E '^(FAMILY|BOUND)' audit.txt > audit.bounds
cmp quad.bounds audit.bounds
printf '%s\n' 'Alle Referenzen identisch; unabhängige Vierergrenzen identisch.'
