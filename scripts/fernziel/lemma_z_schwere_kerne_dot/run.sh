#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
cd "$tmp"
python3 "$base/geometry.py" > geometry.txt
diff -u "$base/ref/geometry.txt" geometry.txt
diff -u "$base/ref/sec17.txt" sec17.generated
"${CC:-cc}" -O3 -std=c99 -Wall -Wextra "$base/disc.c" -o disc
./disc < sec17.generated > disc.txt
diff -u "$base/ref/disc.txt" disc.txt
python3 "$base/families.py" > families.txt
diff -u "$base/ref/families.txt" families.txt
python3 "$base/algebra.py" > algebra.txt
diff -u "$base/ref/algebra.txt" algebra.txt
printf '%s\n' 'All five reference comparisons OK.'
