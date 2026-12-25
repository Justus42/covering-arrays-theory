#!/bin/sh
# STAERKE5-S: Vermutung (S) und Satz W.  Laufzeit etwa 1-2 min mit 4 Kernen; jede Einzelrechnung unter 1 min.
# Langlaeufe (Ordnung 729, 3125): lauf_lang.sh.  Erwartet: ueberall "Fehler 0", "Satz W: gilt", SAT-Faelle UNSAT
# (ausser Kontrollen).  Ausgabe bytegleich zu output.txt; Laufzeiten und Knotenzahlen gehen auf stderr.
# Braucht: gcc, python3, python-sat (pip install python-sat).
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/wsuche" wsuche.c -lpthread
gcc -O2 -Wall -o "$W/csuche" ../staerke5_do_parabeln/csuche.c -lpthread

echo "== A. Strukturaussagen an Zufallsbeispielen (Satz O (b), Satz K, Lemma Delta, Lemma F) =="
python3 struktur.py

echo "== B. Satz W vollstaendig (wsuche, Normierung M(e_0) = 0) =="
for a in "koerper 3 2 0" "koerper 5 2 0" "koerper 7 2 0" "koerper 3 3 0" "koerper 3 3 1" "koerper 3 4 0" "dickson 3 2 1" \
         "koerper 3 5 0" "koerper 3 5 1" "koerper 3 5 2" "koerper 5 3 1" "koerper 7 3 1" "dickson 5 2 1" \
         "koerper 11 3 1" "koerper 13 3 1" "dickson 7 2 1" "koerper 17 3 1" "koerper 19 3 1"; do
  $W/wsuche $a 4
done

echo "== C. Gegenprobe mit csuche (Nachtrag 244, Skalierungssymmetrie) fuer die neuen Ordnungen 1331, 2197 =="
for a in "11 3 1:12" "13 3 1:14"; do $W/csuche suche $a 4; done

echo "== D. (S) fuer alle planaren Funktionen, q <= 13, per SAT =="
python3 sat_s.py 3 2 kontrolle
python3 sat_s.py 3 2 ohneplanar:unabh
python3 sat_s.py 3 2 unabh
for p in 5 7 11 13; do
  python3 sat_s.py $p 1 kontrolle
  python3 sat_s.py $p 1 ohneplanar:lam=2
  L=2; while [ $L -le $((p - 2)) ]; do python3 sat_s.py $p 1 lam=$L; L=$((L + 1)); done
done

echo "== E. Isotopie-Invarianten: Ordnungen der Idealisatoren der Spreizmenge (Koerper: beide q) =="
for a in "koerper 3 3 1" "koerper 3 5 1" "koerper 3 5 2" "koerper 5 3 1" "koerper 7 3 1" "koerper 11 3 1" "koerper 13 3 1" \
         "koerper 17 3 1" "koerper 19 3 1" "dickson 3 2 1" "dickson 5 2 1" "dickson 7 2 1" \
         "koerper 3 6 0" "koerper 3 6 2" "koerper 5 5 1" "ganley 3" "cg 3" "dickson 3 3 1"; do
  IDEAL=1 $W/wsuche $a 1
done
