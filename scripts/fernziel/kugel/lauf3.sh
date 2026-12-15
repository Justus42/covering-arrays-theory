#!/bin/bash
# Lauf 3: Ist Satz M lokal maximal?  SA (sa.c, Tauschzuege) mit Start im Matching-Paar
# (zaehle.matching_paar, c1=0, c2=1), Groesse m = e(Satz M) und m = e(Satz M) +- q,
# niedrige Starttemperatur.  Ausgaben roh/lauf3/, Protokoll roh/lauf3/protokoll.txt.
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d); export B
gcc -O2 -o "$B/sa" sa.c -lm || exit 1
mkdir -p roh/lauf3; export PROT=roh/lauf3/protokoll.txt
echo "START $(date '+%F %T') $(nproc) Kerne $(gcc --version|head -1)" > $PROT
for qr in "7 4" "9 4" "11 4" "7 6"; do
  set -- $qr; q=$1; r=$2
  python3 gen.py quot $q $((r-1)) $r simplex > $B/lin_q${q}_r${r}.txt
  python3 -c "
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'../packung')
from koerper import Koerper; from zaehle import matching_paar
q,r=$q,$r; K=Koerper(q)
for y in matching_paar(K,r,0,1):
    print(sum(v*q**(r-2-k) for k,v in enumerate(y[:-1])))" > $B/start_q${q}_r${r}.txt
done
for qr in "7 4" "9 4" "11 4" "7 6"; do
  set -- $qr; q=$1; r=$2; e=$(( q**(r-3)*(q-1) ))
  for m in $e $((e+q)) $((e-q)); do for T0 in 1 4; do echo "$q $r $m $T0"; done; done
done | xargs -P 2 -n 4 bash -c 'q=$0; r=$1; m=$2; T0=$3; st=30000000; W=$((3*r*q)); t0=$(date +%s)
  $B/sa $m $st 1 $T0 0.05 $W $B/start_q${q}_r${r}.txt < $B/lin_q${q}_r${r}.txt > roh/lauf3/lin_q${q}_r${r}_m${m}_T${T0}_s1.txt
  echo "$(date +%T) lin_q${q}_r${r} m=$m seed=1 steps=$st T0=$T0 T1=0.05 W=$W start=SatzM sek=$(( $(date +%s)-t0 ))" >> $PROT'
echo "ENDE $(date '+%F %T')" >> $PROT
