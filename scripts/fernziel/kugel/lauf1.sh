#!/bin/bash
# Lauf 1: feste Groesse |S| = q^{r-2} + m, Tauschzuege (sa.c), volle Huellen
# (linear und nichtlinear).  Ausgaben roh/lauf1/<inst>_m<m>_s<seed>.txt,
# Protokoll roh/lauf1/protokoll.txt.  Aufruf: ./lauf1.sh
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d); export B
gcc -O2 -o "$B/sa" sa.c -lm || exit 1
mkdir -p roh/lauf1; export PROT=roh/lauf1/protokoll.txt
echo "START $(date '+%F %T') $(nproc) Kerne $(gcc --version|head -1)" > $PROT
for qr in "5 4" "7 4" "8 4" "9 4" "11 4" "5 5" "7 5" "7 6"; do
  set -- $qr; python3 gen.py quot $1 $(($2-1)) $2 simplex > $B/lin_q$1_r$2.txt
done
for q in 5 7 8; do python3 gen.py latin $q 4 1 > $B/lat_q${q}_r4.txt; done
for f in $B/lin_* $B/lat_*; do
  n=$(basename $f .txt); q=$(echo $n | sed 's/.*_q\([0-9]*\)_.*/\1/'); r=$(echo $n | sed 's/.*_r\([0-9]*\).*/\1/')
  b=$(python3 -c "print($q**($r-3))")
  for m in $((q)) $((2*q)) $((b*q/2)) $((b*(q-1))) $((3*b*(q-1)/2)) $((2*b*(q-1))); do
    for seed in 1 2; do echo "$n $m $seed $q $r"; done
  done
done | sort -u | xargs -P 4 -n 5 bash -c 'n=$0; m=$1; seed=$2; q=$3; r=$4; st=100000000
  T0=$((r*q/2)); W=$((3*r*q)); t0=$(date +%s)
  $B/sa $m $st $seed $T0 0.05 $W < $B/$n.txt > roh/lauf1/${n}_m${m}_s${seed}.txt
  echo "$(date +%T) $n m=$m seed=$seed steps=$st T0=$T0 T1=0.05 W=$W sek=$(( $(date +%s)-t0 ))" >> $PROT'
echo "ENDE $(date '+%F %T')" >> $PROT
