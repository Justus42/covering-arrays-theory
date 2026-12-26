#!/bin/sh
set -eu
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cd "$tmp"
python3 "$base/src/four.py" 5 > four5.txt
python3 "$base/src/four.py" 7 > four7.txt
python3 "$base/src/pent.py" > pent.txt
python3 "$base/src/registry.py" > registry.txt
c++ -O3 -std=c++17 "$base/src/matrix_color.cpp" -o matrix_color
c++ -O3 -std=c++17 "$base/src/matrix_cover.cpp" -o matrix_cover
./matrix_color matrices0.txt matrices1.txt > color.txt 2>progress.txt
./matrix_cover matrices0.txt matrices1.txt > cover.txt
cat four5.txt four7.txt pent.txt registry.txt color.txt cover.txt > output.txt
cat output.txt
diff -u "$base/ref/referenz.txt" output.txt
echo 'Referenzvergleich: identisch'
