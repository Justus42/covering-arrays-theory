#!/usr/bin/env bash
# Reproduktion aller Rechnungen zu docs/fernziel/LEMMA_Z_GROSS_OPUS.md (nur Python-Standardbibliothek).
# Vergleicht die Ausgabe mit output.txt. Laufzeit etwa 1 Minute auf 4 vCPU (ein Kern genutzt).
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
{
  echo "== E0 Selbsttests (Koerper, PG(2,q), Matching/Ueberdeckung, Spaltenmengen)"
  python3 gf.py
  python3 graphs.py
  python3 korang3.py
  echo "== E1 Schranken aus Satz C / Korollar D (exakt, Fractions)"
  python3 schranken.py 3000
  echo "== E2 W-Schichten zu Kegelschnitt-Spalten (Korollar D) und anderen Spaltenmengen"
  for a in "kegel 5 1" "kegel 7 1" "kegel 7 2" "kegel 8 2" "kegel 9 2" "kegel 9 3" "kegel 11 1" "kegel 11 2"; do
    python3 suche.py $a 6 1 0 400
  done
  for a in "linie_punkt 7 3" "linie_punkt 9 3" "zwei_linien 7 3" "zwei_linien 8 2"; do
    python3 suche.py $a 6 1 0 400
  done
  python3 suche.py zwei_linien 9 6 4 1 0 50
  python3 suche.py zwei_linien 9 8 4 1 0 50
  for s in 1 2 3; do python3 suche.py zufall 7 2 6 1 $s 400; done
  echo "== E3 Ebenes Modell: Baer-Spalten (D_K = Baer-Unterlinie) und Frobenius-Graph"
  python3 eben.py baer 9 1 30 2 3000
  python3 eben.py baer 9 2 6 23 2000
  python3 eben.py baer 16 1 6 2 3000
  python3 eben.py frob 27 1 4 11 2000
  echo "== E4 Zeugen im Raummodell und Lift in [5]^5"
  python3 zeugen.py 1
  echo "== E5 Satz G (Zwei-Blatt, Kneser)"
  python3 kneser.py 1
} > output.neu.txt 2>&1
if [ -f output.txt ]; then
  diff output.txt output.neu.txt && rm output.neu.txt && echo "run_all: Ausgabe stimmt mit output.txt ueberein"
else
  mv output.neu.txt output.txt && echo "run_all: output.txt neu geschrieben"
fi
