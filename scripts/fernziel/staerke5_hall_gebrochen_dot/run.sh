#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
ROOT=$(pwd)
rm -rf work
mkdir -p work/bin work/a work/b
CXX=${CXX:-c++}
compile(){ "$CXX" -O3 -std=c++17 "$ROOT/src/$1.cpp" -o "$ROOT/work/bin/$1"; }
for x in mixed opposite opposite3 oppositeDD sameDD doubleDD-clique clique_control; do compile "$x"; done
(
 cd work/a
 ../bin/mixed 5 > mixed5.txt
 ../bin/mixed 7 > mixed7.txt
 ../bin/opposite 5 > opposite5.txt
 ../bin/opposite 7 > opposite7.txt
 ../bin/opposite3 7 > opposite3-7.txt
 ../bin/oppositeDD 7 27 > oppositeDD7.txt
 ../bin/sameDD 7 27 0 > sameDD7-affine.txt
 ../bin/sameDD 7 27 1 > sameDD7-reciprocal.txt
 python3 "$ROOT/src/check_fraction.py" > check_fraction.txt
 python3 "$ROOT/src/local.py" > local.txt
 for f in mixed5.txt mixed7.txt opposite5.txt opposite7.txt opposite3-7.txt oppositeDD7.txt sameDD7-affine.txt sameDD7-reciprocal.txt check_fraction.txt local.txt; do cmp "$f" "$ROOT/ref/$f"; done
) & p1=$!
(
 cd work/b
 ../bin/doubleDD-clique 7 29 2000000 > doubleDD7-clique.txt
 ../bin/clique_control 5 > clique-control5.txt
 ../bin/clique_control 7 > clique-control7.txt
 for f in doubleDD7-clique.txt clique-control5.txt clique-control7.txt; do cmp "$f" "$ROOT/ref/$f"; done
) & p2=$!
s1=0;s2=0
wait "$p1" || s1=$?
wait "$p2" || s2=$?
[ "$s1" -eq 0 ] && [ "$s2" -eq 0 ] || { echo "replay failure $s1/$s2" >&2; exit 1; }
for f in mixed5.txt mixed7.txt oppositeDD7.txt sameDD7-affine.txt sameDD7-reciprocal.txt; do cat work/a/"$f"; done
tail -1 work/b/doubleDD7-clique.txt
cat work/b/clique-control5.txt work/b/clique-control7.txt
echo 'Referenzen identisch.'
