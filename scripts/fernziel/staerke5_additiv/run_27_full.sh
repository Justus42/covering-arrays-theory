#!/bin/sh
# Order 27: all 13 triple classes per pair orbit (complete count of arcs of the form modulo translations),
# plus the second program on the semifield plane at type I. About 1.5 hours on 4 cores. Writes output_27_full.txt.
set -e
cd "$(dirname "$0")"
gcc -O2 -w -o arcs27 arcs27.c; gcc -O2 -w -o check2_27 check2_27.c
rm -rf tmp27; mkdir tmp27; for i in 1 2 3 4 5 6 7; do sed -n "${i}p" reps27.txt > tmp27/rep_$i; done
ls tmp27/rep_? | xargs -P 4 -I{} sh -c './arcs27 0 1000 < {} > {}.out'
{ for i in 1 2 3 4 5 6 7; do echo "representative $i"; cat tmp27/rep_$i.out; done
  echo "== second program: semifield plane (representative 7), pair {0,6} (type I), first 8 third lines =="
  sed -n 7p reps27.txt | ./check2_27 0 6 8
  echo "== second program: Hering plane (representative 5), pair {0,1}, first 4 third lines =="
  sed -n 5p reps27.txt | ./check2_27 0 1 4; } > output_27_full.txt 2>&1
rm -rf tmp27
