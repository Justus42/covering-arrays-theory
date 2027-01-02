#!/bin/bash
# Messung 3: Orbital-Fixing auf 5 Spezies (+ n06k2-21 als Segment-Spezies), Tiefen D = 0..5, zwei Musterwahlen
# (dyn: wenigste verfügbare Treffer nach Nullung; stable: Zähler ohne Nullung, Baum ⊆ Baum ohne Symmetrie).
# Dazu je Spezies skip (D = 1): Bahn nur unter den Geschwistern der Wurzel überspringen, ohne Nullung in den Teilbäumen
# (Wurzel-Symmetrie, aber an der Wurzel des Checker-Baums), und today: die heutige Wurzel-Symmetrie (sym.py: Wurzelspalte
# und Vertreter) mit Teilbäumen nach der Regel von export.ec_np, also der geplante Lean-Baum in Checker-Zählweise.
# Zeugenprotokolle in $WORK/m3/, geprüft mit verify_witness.py. Parallel über JOBS Prozesse (Standard 4).
# Vorhandene Ergebnisdateien in $WORK/m3 werden wiederverwendet (für einen Neulauf $WORK/m3 löschen).
set -u
source "$(dirname "$0")/env.sh"
D3=$WORK/m3; mkdir -p $D3; cd $D3
gcc -O2 -Wall -o ofix $HERE/ofix.c
SP="${SPECIES:-06 16 18 34 84 21}"
for s in $SP; do grep -q '^ROOT' sp_$s.txt 2>/dev/null || python3 $HERE/prep_species.py n06k2-$s sp_$s.txt; done
jobs_list=()
for s in $SP; do jobs_list+=("$s skip 1" "$s today 0"); for sel in dyn stable; do for D in 0 1 2 3 4 5; do
  [ $sel = stable ] && [ $D = 0 ] && continue
  jobs_list+=("$s $sel $D")
done; done; done
run1() { s=$1; sel=$2; D=$3; log=-; [ $D -gt 0 ] && log=w_${s}_${sel}_$D.txt
  [ -s r_${s}_${sel}_$D.txt ] && { [ $D = 0 ] || grep -q Zeugen r_${s}_${sel}_$D.txt; } && return   # vorhandenes Ergebnis wiederverwenden
  if [ $sel = today ]; then OF_MODE=today ./ofix sp_$s.txt 0 - > r_${s}_${sel}_$D.txt 2>&1; return
  elif [ $sel = skip ]; then OF_MODE=skip ./ofix sp_$s.txt $D $log > r_${s}_${sel}_$D.txt 2>&1
  else OF_SEL=$sel ./ofix sp_$s.txt $D $log > r_${s}_${sel}_$D.txt 2>&1; fi
  if [ $D -gt 0 ]; then python3 $HERE/verify_witness.py sp_$s.txt n06k2-$s $log >> r_${s}_${sel}_$D.txt 2>&1; gzip -f $log; fi; }
export -f run1; export HERE
printf '%s\n' "${jobs_list[@]}" | xargs -P ${JOBS:-4} -L 1 bash -c 'run1 $0 $1 $2'
for s in $SP; do for sel in today skip dyn stable; do for D in 0 1 2 3 4 5; do f=r_${s}_${sel}_$D.txt; [ -s $f ] && { echo "== n06k2-$s sel=$sel D=$D"; sed 's/ time=[0-9.]*s//' $f; }; done; done; done
