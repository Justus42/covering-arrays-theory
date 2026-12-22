#!/bin/sh
# T4-SATZ-K-FALSIFIKATION: Flocks, Ebenen, Lemmata, exakte Bogensuche (zwei Programme).
# Nur Python 3 + NumPy + gcc. Deterministisch. Laufzeit etwa 5 min (ein Thread).
set -eu
cd "$(dirname "$0")"
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
echo "### Teil 1-2: Flocks, Axiome, Miquel-Test, bogenfreie Lemmata"
python3 -B check_planes.py 2>/dev/null
echo
echo "### Teil 3: exakte Bogensuche, Programm 1 (arcsearch.c, ohne Symmetrie)"
gcc -O2 -std=c99 -Wall -o "$W/arcsearch" arcsearch.c
python3 -B make_tables.py "$W"
for f in miq3 miq4 miq5 miq7 miq8 miq9 miq11 miq13 ovo8_x4 ovo8_x6; do
  printf '%s: ' "$f"; "$W/arcsearch" "$W/$f.txt" "$W/$f.wit" | tail -1
done
echo "Zeugen q=3 (erste 3 von 54):"; head -3 "$W/miq3.wit"
echo "Unabhaengige Pruefung der 54 Zeugen bei q=3 (jeder Kreis trifft hoechstens 3):"
python3 -B -c "
import sys
q=3; T=[list(map(int,l.split())) for l in open('$W/miq3.txt').read().split('\n')[1:] if l]
W=[list(map(int,l.split())) for l in open('$W/miq3.wit') if l.strip()]
print(len(W), 'Zeugen, verschieden:', len(set(map(tuple,W))), ', max. Treffer:', max(sum(a==b for a,b in zip(r,K)) for K in W for r in T))
"
echo "Normierung fix3 (elation-Ebenen, Kontrolle der Zaehlung):"
for f in miq3 miq5 miq7 miq9 miq11 miq13; do
  printf '%s: ' "$f"; "$W/arcsearch" "$W/$f.txt" fix3 | tail -1
done
echo
echo "### Teil 3: exakte Bogensuche, Programm 2 (arcsearch2.py, Vorwaertspruefung, andere Reihenfolge)"
for f in miq3 miq5 miq7 miq9 miq11 miq13 ovo8_x4; do
  python3 -B arcsearch2.py "$W/$f.txt"
done
