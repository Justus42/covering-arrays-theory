#!/usr/bin/env bash
# Rechnet E1-E6 nach und vergleicht mit output.txt.  Braucht Python 3 und OR-Tools (CP-SAT) fuer E3-E6.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
{
  echo "== E1 Satz F3: Normalform ohne Loeser, q = 9 und q = 27"
  python3 satz_f3.py 9 27
  echo "== E2 Lemma A (Formel exakt) und Lemma T an zufaelligen Schichten"
  python3 lemma_a.py 9 frob1 1 5
  python3 lemma_a.py 9 frob1 2 5
  python3 lemma_a.py 9 frob1 3 5
  python3 lemma_a.py 16 frob2 3 3
  python3 lemma_a.py 25 frob1 4 3
  python3 lemma_a.py 27 frob1 2 3
  python3 lemma_a.py 27 spur3 2 3
  echo "== E3 reine 1-Phantome, ebenes Modell: Kontrollen (h = 2) und F_s-lineare Spalten vom Rang h >= 3"
  python3 phantom1.py 9 frob1 60
  python3 phantom1.py 16 frob2 60
  python3 phantom1.py 25 frob1 60
  python3 phantom1.py 27 frob1 120 0
  python3 phantom1.py 27 frob1 120
  python3 phantom1.py 27 spur3 120 0
  python3 phantom1.py 27 spur3 120
  python3 phantom1.py 64 frob2 600
  python3 phantom1.py 81 spur3 600
  python3 phantom1.py 81 frob1 600
  echo "== E4 Ueberschuss 2, Richtungen = Quadrate"
  python3 zwei.py disk 27
  python3 zwei.py disk 81
  python3 zwei.py ganz 9
  python3 zwei.py ganz 27
  for q in 5 7 9 11 13 17 19 27; do python3 zwei.py hyperbel $q 120; done
  python3 zwei.py zentren 9 60
  python3 zwei.py zentren 27 120 -ohne
  python3 zwei.py zentren 27 120
  python3 zwei.py zentren 81 600
  echo "== E5 groesstes Matching bei q = 9 (Abgleich mit Nachtrag 282)"
  python3 maxm.py 9 sq 2 120
  python3 maxm.py 9 sq 3 300
  echo "== E6 Paragraph 6 an Baer-Phantomen: Proportionalitaet, beta_1, Produktformel (P), Momente (M)"
  python3 abschnitt6.py 9 16 25 49
} | tee "$tmp"
diff "$tmp" output.txt && echo "run_all: Ausgabe identisch mit output.txt"
