#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c source/SHA256SUMS
sha256sum -c reference/catalogue.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
cp prepare.py crosscheck.py check.cpp "$tmp/"
cp -r source "$tmp/"
cd "$tmp"
python3 prepare.py > output.txt
${CXX:-c++} -std=c++17 -O3 check.cpp -o check
./check >>output.txt
python3 crosscheck.py >>output.txt
for f in catalogue49.txt demp973.txt metadata.jsonl source_invariants.txt demp-crosswalk.txt; do
    cmp "$f" "$base/$f"
done
diff -u "$base/reference/output.txt" output.txt
cat output.txt
echo 'Reference output and catalogue files identical.'
