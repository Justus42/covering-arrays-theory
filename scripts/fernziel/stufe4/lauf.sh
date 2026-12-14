#!/bin/sh
# Stufe 4: protokollierte Laeufe.  Aufruf im Verzeichnis scripts/fernziel/stufe4:
#   sh lauf.sh
# Rohausgaben nach roh/.  Das Binary wird nach $BIN (Standard /tmp) gebaut.
# Die beiden T-Dateien roh/suche_T_q4.txt und roh/suche_T_q5.txt stammen aus
#   suche 4 5 1000 30000000 1 1500 60 voll
#   suche 5 6 1000 150000000 13 250 15 voll
# und werden hier nicht neu erzeugt (Kopfzeile der Dateien nennt den Aufruf).
set -u
BIN=${BIN:-/tmp}/suche_stufe4
cc -O2 -Wall -o "$BIN" suche.c -lm || exit 1
P=roh/lauf_protokoll.txt
: > "$P"

# --- 1. Suche im 4-Flach und 5-Flach, fester Ueberschuss, je 30 Mio. Schritte
lauf_suche() {  # q r e start seed
  f=roh/suche_q$1_r$2_e$3_$4.txt
  "$BIN" "$1" "$2" 0 30000000 "$5" 3 0.3 "$4" "$3" > "$f" 2>&1
  echo "suche q=$1 r=$2 e=$3 start=$4 seed=$5: $(grep bester "$f")" >> "$P"
}
n=0
for job in "5 4 6 mds 1" "5 4 9 mds 1" "5 4 9 voll 1" "5 4 12 mds 1" \
           "7 4 12 mds 1" "7 4 24 mds 1" "7 4 24 voll 1" "7 4 30 mds 1" \
           "7 4 30 voll 1" "7 4 36 mds 1" "7 4 42 mds 1" \
           "11 4 60 mds 1" "11 4 90 mds 1" "11 4 90 voll 1" "11 4 110 mds 1" \
           "7 5 21 mds 1" "7 5 42 mds 1" "7 5 84 mds 1"; do
  lauf_suche $job &
  n=$((n+1))
  if [ $((n % 4)) -eq 0 ]; then wait; fi
done
wait

# --- 2. tau und Nachzaehlung je Suchergebnis
for f in roh/suche_q*_r*_e*.txt; do
  q=$(echo "$f" | sed 's/.*suche_q\([0-9]*\)_r.*/\1/')
  r=$(echo "$f" | sed 's/.*_r\([0-9]*\)_e.*/\1/')
  python3 tau.py datei "$q" "$r" "$f" 120
done > roh/tau_suche.txt 2>&1
echo "tau_suche fertig" >> "$P"

# --- 3. Schnitte echter T
python3 t_schnitte.py 4 60 2 30 roh/suche_T_q4.txt > roh/t_schnitte_q4.txt 2>&1
echo "t_schnitte q=4 fertig" >> "$P"
# q = 5 getrennt gelaufen: python3 t_schnitte.py 5 0 1 60 roh/suche_T_q5.txt > roh/t_schnitte_q5.txt

# --- 4. Kosten schwerer Flaechen
for m in eine kreuz paar stern; do python3 kreuz_kosten.py 5 $m 40; done > roh/kosten_q5.txt 2>&1
python3 kreuz_kosten.py 7 kreuz 150 3,4,5,6,7 > roh/kosten_q7_kreuz.txt 2>&1
python3 kreuz_kosten.py 7 paar 150 4,7 > roh/kosten_q7_paar.txt 2>&1
python3 kreuz_kosten.py 7 kreuz_fest 300 9 > roh/kreuz_fest_q7_e9.txt 2>&1
python3 kreuz_kosten.py 7 kreuz_fest 300 10 > roh/kreuz_fest_q7_e10.txt 2>&1
echo "kosten fertig" >> "$P"
echo "ENDE" >> "$P"
