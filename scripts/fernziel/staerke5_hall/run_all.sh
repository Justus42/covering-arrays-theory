#!/usr/bin/env bash
# Reproduktion zu docs/fernziel/STAERKE5_HALL_OPUS.md.  Nur Standardwerkzeuge (gcc, python3).
# Aufruf: ./run_all.sh          (Standardteil, ca. 16 min)
#         FULL=1 ./run_all.sh   (zusaetzlich HK-Probe p=5 mit 12 Klassen und Proben p=7, mehrere Stunden)
# Ausgabe: output.txt (bzw. output_full.txt), deterministisch; Abschnittszeiten in laufzeit_lauf.txt (nicht versioniert).
set -euo pipefail
cd "$(dirname "$0")"
W=$(mktemp -d)
gcc -O2 -o dd dd.c; gcc -O2 -o hk hk.c; gcc -O2 -o rank1 rank1.c
OUT=output.txt; [ "${FULL:-0}" = 1 ] && OUT=output_full.txt
exec > >(tee "$OUT") 2>&1
T0=$(date +%s); : > laufzeit_lauf.txt
sec(){ echo "== $*"; echo "[$(( $(date +%s) - T0 )) s] $*" >> laufzeit_lauf.txt; }

sec "A  Hall-Spreizungen: Bahnen verborgener Paare (Nr, Typ, Groesse, Vertreter)"
for p in 3 5 7; do echo "p=$p"; python3 hall.py $p orbits; done

sec "B  Lemma DD vollstaendig in Hall(25), alle 8 Paarbahnen (erwartet sols=0)"
for pr in "0 1" "0 3" "0 4" "0 5" "0 20" "20 21" "20 22" "20 23"; do
  python3 hall.py 5 pair $pr > $W/in.txt
  echo "Paar $pr:"; ./dd 1 0 < $W/in.txt | grep -E "^(depths|sols)"
done
sec "B' Positivkontrolle PG(2,25), Paar 0 3 der regulaeren Spreizung (erwartet sols=2)"
python3 hall.py 5 pair 0 3 regular > $W/reg.txt; ./dd 10 0 < $W/reg.txt | grep -E "^(depths|sols)"

sec "C  Was toetet die Suche: Kern 1 Baer + 11 geerbte (Paar 0 1), jede Streichung loesbar"
python3 hall.py 5 pair 0 1 > $W/h01.txt
python3 probes.py $W/h01.txt typ d 0
python3 probes.py $W/h01.txt typ h 0
python3 probes.py $W/h01.txt kern 5,11,2,9,4,10,22,17,6,1,8,15 0
sec "C' Zufallsproben 1 Baer + k geerbte (Seed 1)"
python3 probes.py $W/h01.txt dk 1:9,1:11,1:13 0 2 1

sec "D  Rang-1-Fall (Satz R1): p=5, Typ dd (20 Klassen), dh (19), hh (18, alle vier hh-Bahnen)"
python3 rank1in.py 5 | ./rank1 1 0
python3 rank1in.py 5 0 | ./rank1 1 0
for pr in "0 1" "0 3" "0 4" "0 5"; do python3 rank1in.py 5 $pr | ./rank1 1 0; done
echo "Schwelle p=5 (erste K Klassen):"; for K in 10 11 12; do echo "K=$K"; python3 rank1in.py 5 first $K | ./rank1 1 0; done

sec "E  Lemma SK (Segre-Kegelschnitt), vollstaendige Probe"
for q in 5 7 9 11 13 25; do python3 segre_check.py $q; done

if [ "${FULL:-0}" = 1 ]; then
  sec "F  HK-Programm (unabhaengig von dd): p=5, 1 Baer + 12 geerbte (Datei hk12.in)"
  ./hk 1 0 < hk12.in | grep -E "^(depths|sols)"
  sec "G  p=7: Rang-1 Typ dd/dh/hh (42/41/40 Klassen), Grenze 2e8 Knoten"
  for d in "" "0" "0 1"; do python3 rank1in.py 7 $d | ./rank1 1 200000000; done
  sec "H  p=7: Lemma DD, Paar 42 43 (dd), 1 Baer + k geerbte, Grenze 2e7 Knoten"
  python3 hall.py 7 pair 42 43 > $W/h49.txt
  python3 probes.py $W/h49.txt dk 1:12,1:16 20000000 1 1
fi
sec "Ende"
rm -rf $W
