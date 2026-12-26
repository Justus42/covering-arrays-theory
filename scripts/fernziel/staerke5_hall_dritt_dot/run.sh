#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
export PYTHONSAFEPATH=1
rm -rf work
mkdir -p work/ref
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 src/coupled.cpp -o work/coupled
"$CXX" -O3 -std=c++17 src/carrier.cpp -o work/carrier
cd work
run() {
 name=$1; p=$2; mode=$3; case0=$4; shift 4
 python3 "$ROOT/src/mkin.py" "$p" "$mode" "$case0" > inp
 ./coupled "$@" < inp > "ref/$name.txt"
 cmp "ref/$name.txt" "$ROOT/ref/$name.txt"
}
# two disjoint process groups, separate temporary input files
(
 mkdir -p p5; cd p5; mkdir -p ref; ln -s ../coupled coupled
 run k25-one 5 1 K25 0
 run k25-two 5 2 K25 0
 run k25-minus 5 1 K25minus 0
 run p5-dd 5 2 dd 0
 run p5-dh 5 2 dh 0
 run p5-hh 5 2 hh 0
 run p5-k25-holonomy 5 2 K25 0 6 0
 python3 "$ROOT/src/check.py" > ref/check-core.txt
 cmp ref/check-core.txt "$ROOT/ref/check-core.txt"
 python3 "$ROOT/src/local_construct.py" > ref/local_construct.txt
 cmp ref/local_construct.txt "$ROOT/ref/local_construct.txt"
) & p1=$!
(
 mkdir -p p7; cd p7; mkdir -p ref; ln -s ../coupled coupled
 run p7-dd-cap 7 2 dd 2000000
 run p7-dd-diverse256 7 2 dd 2000000 7 256 1 173
 ../carrier 5 > ref/carrier5.txt; cmp ref/carrier5.txt "$ROOT/ref/carrier5.txt"
 ../carrier 7 > ref/carrier7.txt; cmp ref/carrier7.txt "$ROOT/ref/carrier7.txt"
) & p2=$!
s1=0;s2=0
wait "$p1" || s1=$?
wait "$p2" || s2=$?
[ "$s1" -eq 0 ] && [ "$s2" -eq 0 ] || { echo "replay failure: $s1/$s2" >&2; exit 1; }
for f in p5/ref/check-core.txt p5/ref/local_construct.txt p5/ref/p5-k25-holonomy.txt p7/ref/p7-dd-diverse256.txt p7/ref/carrier5.txt p7/ref/carrier7.txt; do cat "$f"; done
echo 'Referenzvergleich: identisch'
