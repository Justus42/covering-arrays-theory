#!/bin/bash
# Lauf 2: Quotientenmodelle F_q^c (c = 3, 4) fuer r = 6, 8; P zufaellig ('gen')
# oder Matching-Paar ('match'); feste Groesse, Tauschzuege (sa.c).
# Ausgaben roh/lauf2/<inst>_m<m>_s<seed>.txt, Protokoll roh/lauf2/protokoll.txt.
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d); export B
gcc -O2 -o "$B/sa" sa.c -lm || exit 1
mkdir -p roh/lauf2; export PROT=roh/lauf2/protokoll.txt
echo "START $(date '+%F %T') $(nproc) Kerne $(gcc --version|head -1)" > $PROT
for x in "8 3 6" "11 3 6" "11 3 8" "13 3 8" "7 4 6" "8 4 8"; do
  set -- $x
  for P in gen match; do
    python3 gen.py quot $1 $2 $3 $P 1 > $B/${P}_q$1_c$2_r$3.txt
  done
done
for f in $B/gen_* $B/match_*; do
  n=$(basename $f .txt); q=$(echo $n | sed 's/.*_q\([0-9]*\)_.*/\1/'); c=$(echo $n | sed 's/.*_c\([0-9]*\)_.*/\1/'); r=$(echo $n | sed 's/.*_r\([0-9]*\).*/\1/')
  b=$(python3 -c "print($q**($c-2))")
  for m in $((b*q/4)) $((b*q/2)) $((b*(q-1))) $((3*b*(q-1)/2)); do
    echo "$n $m 1 $q $r"
  done
done | xargs -P 4 -n 5 bash -c 'n=$0; m=$1; seed=$2; q=$3; r=$4; st=100000000
  T0=$((r*q/2)); W=$((3*r*q)); t0=$(date +%s)
  $B/sa $m $st $seed $T0 0.05 $W < $B/$n.txt > roh/lauf2/${n}_m${m}_s${seed}.txt
  echo "$(date +%T) $n m=$m seed=$seed steps=$st T0=$T0 T1=0.05 W=$W sek=$(( $(date +%s)-t0 ))" >> $PROT'
echo "ENDE $(date '+%F %T')" >> $PROT
