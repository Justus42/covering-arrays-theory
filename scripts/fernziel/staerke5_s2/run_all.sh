#!/bin/sh
# STAERKE5-S2: Satz W fuer alle planaren DO-Funktionen der Ordnung 81, (S) fuer alle planaren Funktionen der
# Ordnung 27, Coulter-Matthews-DO 243, Lemma L.  Laufzeit etwa 4 min (1 Kern; planar_bent 3 3 allein ~3 min).
# Langlauf (Vollstaendigkeitsprobe Ordnung 81 ohne Bueschel-Kanonisierung, 4 x ~15 min): lauf_lang.sh.
# Erwartet: "verletzt 0, Fehler 0", "nicht punktsymmetrisch 0", "Satz W: gilt", "Loesungen 0" (ausser Kontrollen),
# "Abweichungen 0".  Ausgabe bytegleich zu output.txt; Laufzeiten und Knotenzahlen gehen auf stderr.
# Braucht: gcc (C99), libm, pthreads (fuer ../staerke5_s/wsuche.c), python3 (nur Standardbibliothek).
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
H=$(pwd)
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/klass81" klass81.c
gcc -O2 -Wall -o "$W/planar_bent" planar_bent.c -lm
gcc -O2 -Wall -o "$W/bent" bent.c -lm
gcc -O2 -Wall -o "$W/ssuche" ssuche.c
gcc -O2 -Wall -o "$W/wsuche" ../staerke5_s/wsuche.c -lpthread

echo "== A. Satz W fuer alle planaren DO-Funktionen auf F_3^4 (alle kommutativen Praehalbkoerper der Ordnung 81) =="
"$W/klass81"
echo "-- A'. Vereinigung der O(I)-Bahnen (Vergleich mit lauf_lang.sh) --"
BAHN=1 "$W/klass81" | grep -v '^TR' | tail -n 1

echo "== B. Alle bent-Funktionen F_p^n -> F_p, kleine Kontrollen =="
for a in "3 2" "5 1" "7 1"; do "$W/bent" $a; done

echo "== C. Alle planaren Funktionen bis auf affine Aequivalenz und (S): q = 9, 27 =="
"$W/planar_bent" 3 2
"$W/planar_bent" 3 3

echo "== D. (S)-Gegenbeispielsuche Punkt fuer Punkt (ssuche), q <= 13, mit Kontrollen =="
"$W/ssuche" 3 2 0
KONTROLLE=1 "$W/ssuche" 3 2 0
for p in 5 7 11 13; do
  c=2; while [ $c -le $((p - 2)) ]; do "$W/ssuche" $p 1 $c; c=$((c + 1)); done
  KONTROLLE=1 "$W/ssuche" $p 1 2
done

echo "== E. Coulter-Matthews-DO x^10 + s x^6 - x^2 ueber GF(3^5): Satz W und Idealisatoren =="
for s in 1 -1; do
  python3 cm_do_tafel.py 5 $s > "$W/cm_$s.txt"
  (cd "$W" && ./wsuche tafel 3 5 cm_$s.txt 4 && IDEAL=1 ./wsuche tafel 3 5 cm_$s.txt 1)
done
echo "-- Vergleich: Albert x^4, x^10 ueber GF(3^5) --"
for k in 1 2; do IDEAL=1 "$W/wsuche" koerper 3 5 $k 1; done

echo "== F. Lemma L (duales Lokalkriterium) an Beispielen =="
python3 lokal.py
