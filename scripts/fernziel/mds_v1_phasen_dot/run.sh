#!/bin/sh
set -eu
cd "$(dirname "$0")"
CXX=${CXX:-c++}
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT HUP INT TERM
for s in marked permsec_dense group4 support support2; do
 "$CXX" -O3 -std=c++17 "$s.cpp" -o "$dir/$s"
done
"$dir/marked" > marked.out
python3 phase.py > "$dir/phase.out"
"$dir/permsec_dense" 6 > "$dir/degree6.out"
[ "$("$dir/permsec_dense" 5 | head -n 1)" = "P 12" ]
"$dir/group4" > "$dir/group4.out" 2> survivors.txt
head -n 1 survivors.txt | cut -d' ' -f4- | "$dir/support" > "$dir/support.out"
head -n 1 survivors.txt | cut -d' ' -f4- | "$dir/support2" > "$dir/support2.out"
python3 controls.py > "$dir/controls.out"
for f in phase.out degree6.out group4.out support.out support2.out controls.out; do
 diff -u "ref/$f" "$dir/$f"
 cat "$dir/$f"
done
diff -u ref/marked.out marked.out
diff -u ref/survivors.txt survivors.txt
rm marked.out survivors.txt
echo 'Referenzen identisch.'
