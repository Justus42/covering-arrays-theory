#!/usr/bin/env bash
# Reproduktion zu docs/fernziel/STAERKE5_HALL_HH_OPUS.md.  Nur gcc und python3 (Standardbibliothek).
# Aufruf: ./run_all.sh   (ca. 8 min, ein Kern).  Ausgabe: output.txt (deterministisch, ohne Zeiten);
# Abschnittszeiten in laufzeit_lauf.txt (nicht versioniert), gemessene Werte in laufzeit.txt.
set -euo pipefail
cd "$(dirname "$0")"
gcc -O2 -o bfrei bfrei.c
exec > >(tee output.txt) 2>&1
T0=$(date +%s); : > laufzeit_lauf.txt
sec(){ echo "== $*"; echo "[$(( $(date +%s) - T0 )) s] $*" >> laufzeit_lauf.txt; }

sec "A  Bahnen verborgener geerbter Steigungen unter PGammaL(2,p) (h = 0, 1, 2)"
for p in 5 7; do for h in 0 1 2; do python3 orbits.py $p $h; done; done

sec "B  p=5 vollstaendig: kein b-sekantenfreier Bogen der Groesse q-p-1 (hh, 4 Bahnen), q-p (dh), q-p+1 (dd)"
for i in 0 1 2 3; do echo "hh Bahn $i:"; python3 orbits.py 5 2 $i | ./bfrei exist 1 0; done
echo "dh:"; python3 orbits.py 5 1 0 | ./bfrei exist 1 0
echo "dd:"; python3 orbits.py 5 0 0 | ./bfrei exist 1 0
sec "B' p=5 Schwelle (erste K Steigungen) und exaktes Maximum ueber alle Steigungsmengen"
for K in 10 11 12 13; do python3 orbits.py 5 first $K | ./bfrei exist 1 0; done
python3 orbits.py 5 0 0 | ./bfrei max 0

sec "C  p=7: hh direkt (6 Bahnen, Grenze 2e6 Knoten je Bahn, nicht entscheidbar) und Heuristik"
for i in 0 1 2 3 4 5; do echo "hh Bahn $i:"; python3 orbits.py 7 2 $i | ./bfrei exist 1 2000000; done
python3 orbits.py 7 0 0 | ./bfrei greedy 100000 1

sec "D  Huellkurvenprobe (Ball-Lavrauw 39 + Abspaltung) an Kegelschnitt minus s Punkte"
python3 huelle.py 5 4 1; python3 huelle.py 5 7 2; python3 huelle.py 7 6 1; python3 huelle.py 7 10 3
echo "Gegenprobe ohne Voraussetzung |K| >= 2t+2:"; python3 huelle.py 5 8 4; python3 huelle.py 5 10 4

sec "E  Fall A2 exakt: groesste b-sekantenfreie Teilmenge eines Kegelschnitts, alle Lagen von b"
python3 kegel.py 5; python3 kegel.py 7

sec "F  Zahlenbedingungen des Handbeweises"
python3 schranken.py
sec "Ende"
