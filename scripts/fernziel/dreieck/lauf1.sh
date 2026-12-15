#!/bin/bash
# DREIECK-LAUF1: exakte Designs (Existenz/Nichtexistenz), Partnertest,
# Konstruktionen D3/D4, unabhaengige Nachzaehlung.  CP-SAT (OR-Tools),
# je Aufruf feste Zeitgrenze, 4 Threads (qexakt 2), Seed 1 bzw. wie angegeben.
# Ausgabe: roh/lauf1/*.txt, Protokoll roh/lauf1/protokoll.txt
set -u
cd "$(dirname "$0")"
O=roh/lauf1; mkdir -p $O
P=$O/protokoll.txt; : > $P
log() { echo "$(date -u +%FT%TZ) $*" >> $P; }
log start
python3 -c "import ortools; print('ortools', ortools.__version__)" >> $P
for q in 5 7 9 11 13; do python3 konstr.py stern $q; done > $O/konstr.txt
for q in 8 16 32; do python3 konstr.py dreieck $q; done >> $O/konstr.txt
log konstr fertig
: > $O/exakt.txt
for a in "7 3 3" "9 3 4" "11 3 5" "8 3 4" \
         "5 4 2" "7 4 2" "7 4 3" "8 4 2" "8 4 3" "9 4 2" "9 4 3" "9 4 4" "11 4 4" "11 4 5" \
         "7 5 2" "7 5 3" "8 5 2" "8 5 3"; do
  python3 exakt.py $a 600 4 > $O/exakt_$(echo $a | tr ' ' _).txt
  head -2 $O/exakt_$(echo $a | tr ' ' _).txt | tr '\n' ' ' >> $O/exakt.txt; echo >> $O/exakt.txt
  log exakt $a
done
grep '^S' $O/exakt_8_4_3.txt > $O/s_q8_r4_w3.txt
python3 ../kugel/zaehle.py $O/s_q8_r4_w3.txt 8 4 > $O/zaehle_q8_r4_w3.txt
: > $O/partner.txt
for a in "8 2" "8 3" "9 2"; do python3 partner.py $a 600 4 >> $O/partner.txt; log partner $a; done
: > $O/qexakt.txt
for a in "7 3 6 zufall 3 120 2 1" "7 3 6 zufall 3 120 2 2" "7 3 6 zufall 3 120 2 3" \
         "8 3 6 f2ohne6,7 2 120 2 0" "8 3 6 f2ohne6,7 3 120 2 0" "8 2 4 f2 3 60 2 0" "16 2 4 f2 7 60 2 0"; do
  echo "== $a" >> $O/qexakt.txt
  python3 qexakt.py $a | grep -v '^S' >> $O/qexakt.txt
  log qexakt $a
done
log ende
