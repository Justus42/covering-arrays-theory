#!/bin/sh
# Gegenlese STAERKE5-SCHICHT: wiederholt alle Pruefungen des Gegenlesers (ein Kern, unter 3 Minuten).
# Zeilen "FEHLER ..."     : eine eigene Pruefung ist fehlgeschlagen (Bericht oder Programm falsch).
# Zeilen "ABWEICHUNG ..." : eine Aussage des Berichts ist durch die Rechnung widerlegt.
# Nicht enthalten (3 min 14 s): gl_paar.c, Ergebnis in output_paar.txt.
cd "$(dirname "$0")" || exit 2
TMP=$(mktemp -d) || exit 2
trap 'rm -rf "$TMP"' EXIT
gcc -O2 -o "$TMP/gl_planar" gl_planar.c || exit 2
{
  echo "== 1. tw27 (Satz H, Zeuge, Satz E, Formeln §6) =="
  python3 gl_tw27.py
  echo "== 2. PG(2,q), q = 5, 7, 9, 11 (Lemma Z, Satz E, §5, Formeln §6) =="
  python3 gl_pg.py
  echo "== 3. kommutative Praehalbkoerper (Satz H, Folgerung H, Tabelle §3) =="
  python3 gl_halb.py
  echo "== 4. planare Funktionen: Lemma des Gegenlesers (Python) =="
  python3 gl_planar_py.py
  echo "== 5. Ebenen planarer Funktionen (C): Kontrollen x^2/F_7, x^4/F_27 (= tw27), x^2/F_81 =="
  "$TMP/gl_planar" 7 1 2 alle
  "$TMP/gl_planar" 3 3 4 alle
  "$TMP/gl_planar" 3 4 2
  echo "== 6. Coulter-Matthews-Ebenen der Ordnung 81: x^14 und x^42 ueber F_81 =="
  "$TMP/gl_planar" 3 4 14 alle
  "$TMP/gl_planar" 3 4 42 alle
} > "$TMP/out.txt" 2>&1
cat "$TMP/out.txt"
NF=$(grep -c '^FEHLER' "$TMP/out.txt")
NA=$(grep -c '^ABWEICHUNG' "$TMP/out.txt")
echo "Gegenlese: Fehler gesamt $((NF + NA)) (davon $NA Abweichungen vom Bericht in $NA Zeilen, $NF fehlgeschlagene eigene Pruefungen)"
