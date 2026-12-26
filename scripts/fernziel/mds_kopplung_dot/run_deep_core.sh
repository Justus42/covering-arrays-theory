#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p work
g++ -O3 -std=c++17 deep49.cpp -o deep49
g++ -O3 -std=c++17 couple.cpp -o couple
python3 mkpair.py 7 andre_1_2 0 1 > work/andre49.in
for v in $(python3 choose49.py); do
 ./deep49 "work/deep49-$v.rec" 9 200000 "$v" 30 < work/andre49.in > "work/deep49-$v.log"
 printf '%s ' "$v"
 tail -1 "work/deep49-$v.log"
done
: > work/deep49.rec
for v in $(python3 choose49.py); do cat "work/deep49-$v.rec" >> work/deep49.rec; done
./couple work/deep49.rec < work/andre49.in > work/deep49.couplelog
head -1 work/deep49.couplelog
python3 - <<'PY'
from collections import Counter
for f in ('work/andre49.rec','work/deep49.rec'):
 if not __import__('os').path.exists(f):continue
 h=Counter();S=[]
 for line in open(f):
  a=iter(line.split());ds=[]
  for j in range(48):
   v=int(next(a))
   if v<0:ds.append(sum(int(next(a),16).bit_count() for _ in range(38)))
  h.update(ds);S.append(ds.count(1))
 print(f,'total',sum(h.values()),'singleton',h[1],'min-max',min(S),max(S),'minmax-dom',min(h),max(h))
PY
