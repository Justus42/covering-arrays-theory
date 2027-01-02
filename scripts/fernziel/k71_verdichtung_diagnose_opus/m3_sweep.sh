#!/bin/bash
# Messung 3b (für die Hochrechnung): heutige Wurzel-Symmetrie in Checker-Zählweise (today) und
# Orbital-Fixing nur an der Wurzel (D = 1, beide Musterwahlen) für alle
# 95 Spezies außer n06k2-01 (88 Ausschlüsse + 7 Überlebende). Ohne Zeugenprotokoll (die Zeugen der Wurzel sind
# in m3_orbital.sh für 6 Spezies geprüft). Ergebnis: $WORK/m3s/sweep.tsv, Auswertung mit sweep_table.py.
set -u
source "$(dirname "$0")/env.sh"
D3=$WORK/m3s; mkdir -p $D3; cd $D3
gcc -O2 -Wall -o ofix $HERE/ofix.c
ids=$(python3 -c "
import json; d=json.load(open('$HERE/../../../data/mds_q9/classes.json'))
print(' '.join(c['id'][-2:] for c in d if c['n']==6 and c['k']==2 and c['id']!='n06k2-01'))")
# dyn wird bei der heutigen Knotenzahl der Spezies (dlx3, Wurzel-Symmetrie) abgebrochen: darüber zählt sie fürs Minimum nicht.
one() { s=$1; grep -q '^ROOT' sp_$s.txt 2>/dev/null || python3 $HERE/prep_species.py n06k2-$s sp_$s.txt > /dev/null
  [ -s r_${s}_today.txt ] || OF_MODE=today ./ofix sp_$s.txt 0 - > r_${s}_today.txt 2>&1
  cap=$(grep "^n06k2-$s " $D3/k71_sym.txt | cut -d' ' -f2)
  [ -s r_${s}_stable.txt ] || OF_SEL=stable ./ofix sp_$s.txt 1 - > r_${s}_stable.txt 2>&1
  [ -s r_${s}_dyn.txt ] || OF_SEL=dyn ./ofix sp_$s.txt 1 - $cap > r_${s}_dyn.txt 2>/dev/null; }
python3 $HERE/sweep_table.py --k71 > k71_sym.txt
export -f one; export HERE D3
printf '%s\n' $ids | xargs -P ${JOBS:-4} -I{} bash -c 'one {}'
for s in $ids; do for sel in today dyn stable; do
  printf 'n06k2-%s\t%s\t%s\n' $s $sel "$(head -1 r_${s}_$sel.txt | sed -E 's/^\[[a-z]+\] //; s/ time=[0-9.]*s//')"
done; done > sweep.tsv
python3 $HERE/sweep_table.py sweep.tsv
