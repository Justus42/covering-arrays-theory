#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d "${TMPDIR:-/tmp}/andre-d12.XXXXXX")
trap 'rm -rf "$w"' 0 HUP INT TERM
cp "$base"/*.cpp "$base"/*.py "$base"/roots.txt "$w/"
cd "$w"
export PYTHONSAFEPATH=1
export PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1
CXX=${CXX:-g++}
"$CXX" -O3 -std=c++17 find.cpp -o find
"$CXX" -O3 -std=c++17 d12.cpp -o d12
./find > found.txt
cmp found.txt "$base/ref/found.txt"
./d12 > finalpilot.txt
cmp finalpilot.txt "$base/ref/finalpilot.txt"
./d12 old > finalold.txt
cmp finalold.txt "$base/ref/finalold.txt"
for p in quartet involution difftest near47 near77 raymask planes tilecounter audit; do
  python3 "$p.py" > "$p.txt"
  cmp "$p.txt" "$base/ref/$p.txt"
  echo "$p: identisch"
done
printf '%s\n' 'Alle Referenzen identisch.'
