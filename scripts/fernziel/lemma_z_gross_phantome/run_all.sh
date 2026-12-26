#!/usr/bin/env bash
# Rechnet E1-E7 nach und vergleicht mit output.txt.  Braucht Python 3 und OR-Tools (CP-SAT) fuer E3-E7.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
{
  echo "== E1 Baer-Familie (Korollar 4), Raummodell"
  python3 familie.py baer 3 4 5 7 8 9 11 13
  echo "== E2 Untergruppen-Familie (Satz 3)"
  python3 familie.py tabelle 7 9 11 13 16 17 19 23 25 27 29 31 37 41 43 47 49 64 81 121
  echo "== E3 q = 9: alle reinen Phantome; groesste Richtungszahl b fuer kleine q"
  python3 phantom.py alle9
  python3 phantom.py bmax 7 3,4
  python3 phantom.py bmax 8 3,4
  python3 phantom.py bmax 9 4,5
  python3 phantom.py bmax 11 4,5
  python3 phantom.py bmax 13 4,5
  echo "== E4 F_3-lineare Spalten, q = 27 (ebenes Modell)"
  python3 phantom.py linear 27 3 120
  python3 phantom.py linear 27 spur 120
  echo "== E5 MRD-Phantome: h = 2 (Kontrolle), h = 3 ueber F_3 mit Symmetrieansatz"
  python3 mrd.py voll 3 2 60
  python3 mrd.py voll 4 2 60
  python3 mrd.py sym 3 3 1 120
  python3 mrd.py sym 3 3 0 300
  python3 mrd.py frob 3 2 1 60
  python3 mrd.py frob 3 3 1 300
  python3 mrd.py frob 3 3 0 600
  echo "== E6 Korang 4, Normkurve, delta = 1"
  python3 korang4.py 5 300
  echo "== E7 Satz 6 an einer Instanz"
  python3 prim.py 7 1 kegel 300
} | tee "$tmp"
diff "$tmp" output.txt && echo "run_all: Ausgabe identisch mit output.txt"
