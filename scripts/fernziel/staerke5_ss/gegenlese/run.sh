#!/bin/sh
# Gegenlese STAERKE5-SS (eigenfamiliaer): eigene Programme, unabhaengig von typ.c, relax.c, relax.py, lagen.py, koerper.py.
# Aufruf: ./run.sh > output.txt   (deterministisch, keine Zeitangaben; etwa 10 min auf einem Kern, davon gl_relax q=27 etwa 6 min)
set -e
cd "$(dirname "$0")"
B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
gcc -O2 -o "$B/gl_relax" gl_relax.c
gcc -O2 -o "$B/gl_pg8" gl_pg8.c
gcc -O2 -o "$B/gl_plain" gl_plain.c

echo "== (a) Kontrolle: zwei Zusatzgeraden (l_oo, x=0), Boegen durch ein Punktpaar, mit Vertraeglichkeitsgraph der Bahnen =="
for q in 5 7 9 11 13; do "$B/gl_relax" $q 2 graph; done
for q in 17 19; do "$B/gl_relax" $q 2; done
echo
echo "== (a),(b) Relaxation: drei Zusatzgeraden (l_oo, x=0, x=1), mit Vertraeglichkeitsgraph der Bahnen fuer q<=13 =="
for q in 7 9 11 13; do "$B/gl_relax" $q 3 graph; done
for q in 17 19 23 25 27; do "$B/gl_relax" $q 3; done
echo
echo "== Zusatz: vier Zusatzgeraden (l_oo, x=0, x=1, x=1+1) =="
for q in 7 9 11 13 17 19; do "$B/gl_relax" $q 4; done
echo
echo "== Zweite, einfache Zaehlung (feste Reihenfolge, direkter Kollinearitaetstest) als Kontrolle der Vollstaendigkeit =="
for q in 7 9 11 13 17 19; do for j in 2 3 4; do "$B/gl_plain" $q $j; done; done
echo
echo "== (c) PG(2,q), zwei Zusatzgeraden: die 2(q-1) Schichten =="
python3 -B gl_netze.py c
echo
echo "== Zusatz zu (c): PG(2,q), q = 17..27 (Paarvergleiche ueber die direkt geprueften Bahnen abgekuerzt) =="
python3 -B gl_pg_gross.py 17 19 23 25 27
echo
echo "== (d) PG(2,8): die 70 reinen Netze =="
python3 -B gl_netze.py d
echo
echo "== (d) optional: alle Netze von PG(2,8) =="
"$B/gl_pg8"
echo
echo "== (e) tw27 =="
python3 -B gl_netze.py e
