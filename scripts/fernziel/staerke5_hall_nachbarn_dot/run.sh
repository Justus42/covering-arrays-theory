#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p work
for x in normalizers andre canonical_full allmarks normalize single single_norm exceptional familygen familysearch familycontrol; do
 g++ -std=c++17 -O3 "src/$x.cpp" -o "work/$x"
done
cd work
./normalizers 5 >normalizers5.out
./normalizers 7 >normalizers7.out
./andre 7 >andre7.out 2>andre7.err
./canonical_full 7 >canonical_full7.out
./allmarks 7 >allmarks7.txt 2>allmarks7.err
./normalize 7 <allmarks7.txt >normalized7.txt 2>normalized7.err
./exceptional 7 >exceptional-marks7.txt 2>exceptional-marks7.err
mkdir -p exceptionalwork
(cd exceptionalwork && ../normalize 7 <../exceptional-marks7.txt >exceptional-norm7.txt 2>exceptional-norm7.err)
./familygen 7 >families7.txt 2>families7.err
for m in 0 1 3 5 7 11 12 13; do ./single 7 "$m" 41 500000; done >single-allcanonical7.out
(./single_norm 7 0 41 500000 <normalized7.txt >regular-allmarks7.out &&
 ./single_norm 7 1 41 500000 <normalized7.txt >hall-allmarks7.out) & a=$!
(./single_norm 7 11 41 500000 <normalized7.txt >nearfield-allmarks7.out &&
 ./single_norm 7 0 41 500000 <exceptionalwork/exceptional-norm7.txt >exceptional-allmarks7.out) & b=$!
wait "$a";wait "$b"
./familysearch 0 50 41 5000000 <families7.txt >fam0.out & a=$!
./familysearch 50 99 41 5000000 <families7.txt >fam1.out & b=$!
wait "$a";wait "$b"
PYTHONSAFEPATH=1 python3 ../src/finish.py fam0.out fam1.out >families-oneaxis7.out
PYTHONSAFEPATH=1 python3 ../src/regulus_probe.py >regulus_probe.out
PYTHONSAFEPATH=1 python3 ../src/independent.py >independent.out
PYTHONSAFEPATH=1 python3 ../src/markcheck.py >markcheck.out
./familycontrol >familycontrol.out
PYTHONSAFEPATH=1 python3 ../src/summarize.py >summary.out
for x in normalizers5.out normalizers7.out andre7.out canonical_full7.out allmarks7.err normalized7.err exceptional-marks7.err families7.err single-allcanonical7.out regular-allmarks7.out hall-allmarks7.out nearfield-allmarks7.out exceptional-allmarks7.out regulus_probe.out independent.out markcheck.out familycontrol.out families-oneaxis7.out summary.out; do
 cmp "$x" "../ref/$x"
done
cmp exceptionalwork/exceptional-norm7.err ../ref/exceptional-norm7.err
cat summary.out
tail -1 families-oneaxis7.out
echo 'Referenzvergleich: OK'
