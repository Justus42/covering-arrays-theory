#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p work
g++ -O3 -std=c++17 search.cpp -o search
g++ -O3 -std=c++17 couple.cpp -o couple
for id in $(awk '{print $1}' c25.txt); do
 python3 mkpair.py 5 "fable:c25.txt:$id" 25 0 > "work/$id.in"
 if [ "$id" = 83 ]; then
  ./search - 49 < work/83.in > work/des25.log
  tail -n 1 work/des25.log
 else
  ./search "work/$id.fastrec" 49 < "work/$id.in" > "work/$id.fastlog"
  ./couple "work/$id.fastrec" < "work/$id.in" > "work/$id.couplelog"
 fi
done
python3 summary.py
python3 mkpair.py 7 des 0 1 > work/des49.in
python3 controls.py
python3 trace.py
python3 alignment.py
python3 mkpair.py 7 andre_1_2 0 1 > work/andre49.in
printf 'p=7 branch sample: '
python3 choose49.py
for v in $(python3 choose49.py); do
 ./search "work/andre49-$v.rec" 7 200000 "$v" 30 < work/andre49.in > "work/andre49-$v.log"
 printf '%s ' "$v"
 tail -1 "work/andre49-$v.log"
done
# explicitly order the pieces numerically by the four chosen branch values
: > work/andre49.rec
for v in $(python3 choose49.py); do cat "work/andre49-$v.rec" >> work/andre49.rec; done
./couple work/andre49.rec < work/andre49.in > work/andre49.couplelog
head -1 work/andre49.couplelog
