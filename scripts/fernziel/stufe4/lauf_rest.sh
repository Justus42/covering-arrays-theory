#!/bin/sh
# Stufe 4: Rest der protokollierten Laeufe.  lauf.sh wurde am 14.12.2026 nach
# "kosten_q5" durch einen Neustart des Containers abgebrochen (roh/lauf_protokoll.txt
# endet deshalb ohne ENDE; roh/kosten_q7_kreuz.txt enthielt nur die Kopfzeile und
# wird hier neu erzeugt).  Dieses Skript holt Schritt 4 fuer q = 7 nach und
# rechnet zusaetzlich das Stabilitaetsprofil (stabil.py).  Kette A und Kette B
# laufen nebeneinander auf 4 Kernen.
#   sh lauf_rest.sh
set -u
P=roh/lauf_rest_protokoll.txt
: > "$P"
(
python3 kreuz_kosten.py 7 kreuz 150 3,4,5,6,7 > roh/kosten_q7_kreuz.txt 2>&1
python3 kreuz_kosten.py 7 paar 150 4,7 > roh/kosten_q7_paar.txt 2>&1
python3 kreuz_kosten.py 7 kreuz_fest 300 9 > roh/kreuz_fest_q7_e9.txt 2>&1
python3 kreuz_kosten.py 7 kreuz_fest 300 10 > roh/kreuz_fest_q7_e10.txt 2>&1
echo "kosten q=7 fertig" >> "$P"
) &
(
python3 stabil.py 4 4 60 > roh/stabil_q4_r4.txt 2>&1
echo "stabil q=4 fertig (exit=$?)" >> "$P"
python3 stabil.py 5 4 45 > roh/stabil_q5_r4.txt 2>&1
echo "stabil q=5 fertig (exit=$?)" >> "$P"
) &
wait
echo "ENDE" >> "$P"
