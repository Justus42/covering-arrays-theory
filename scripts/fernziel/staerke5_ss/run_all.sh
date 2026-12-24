#!/bin/bash
# run_all.sh -- alle Rechnungen zu STAERKE5_SS_FABLE.md; Ausgabe nach stdout (ohne Zeiten, deterministisch).
# Braucht gcc, python3 und ../staerke5_bz/ueberdeckung.c (unveraendert). Laufzeit etwa 10 min auf einem Kern.
set -euo pipefail
cd "$(dirname "$0")"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
gcc -O2 -o "$T/typ" typ.c
gcc -O2 -o "$T/relax" relax.c
gcc -O2 -o "$T/ueb" ../staerke5_bz/ueberdeckung.c

echo "Teil A. Typ und Regularitaet der bekannten Schichten (typ.c).  Lage ((oo),{a = [x=0], b = l_oo})."
echo "A.1 PG(2,q), q ungerade: die 2(q-1) Schichten c x^2 + m x + t (P) und c/x + m x + t (H)"
for q in 5 7 9 11 13 17 19 23 25 27; do
    echo " PG(2,$q)"
    python3 lagen.py pg$q | "$T/typ"
done
echo "A.2 Ebenen planarer Funktionen"
for x in tw27 cm81 dickson81; do
    echo " $x"
    python3 lagen.py $x | "$T/typ"
done
echo "A.3 PG(2,8): alle Netze der Lage (exakte Ueberdeckung), dann die 70 reinen Netze paarweise"
python3 lagen.py pg8netze "$T/ueb" | "$T/typ"
python3 lagen.py pg8rein | "$T/typ"

echo
echo "Teil B. Relaxation: PG(2,q) mit j Zusatzgeraden (relax.c).  (SS_j): hoechstens j(q-1) paarweise bogenfremde Schichten."
echo "B.1 Kontrolle j = 2"
for q in 5 7 9 11 13 17 19; do python3 relax.py "$T/relax" $q 2; done
echo "B.2 j = 3 (Zusatzgeraden l_oo, [x=0], [x=1])"
for q in 7 9 11 13 17 19 23 25 27; do python3 relax.py "$T/relax" $q 3; done
echo "B.3 j = 4 (Zusatzgeraden l_oo, [x=0], [x=1], [x=2])"
for q in 7 9 11 13 17 19; do python3 relax.py "$T/relax" $q 4; done
echo "B.4 Vertraeglichkeitsgraph der Elationsschichten"
for q in 5 7 9 11 13; do python3 relax.py "$T/relax" graph $q 2; done
for q in 7 9 11 13; do python3 relax.py "$T/relax" graph $q 3; done
echo "Ende"
