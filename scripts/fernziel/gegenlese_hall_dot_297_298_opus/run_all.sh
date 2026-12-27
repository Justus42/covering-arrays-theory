#!/bin/sh
# Gegenlese Hall/Dot 297-298 (Opus): alle Pruefrechnungen.
# Aufruf: sh run_all.sh        (schreibt ausgabe_neu.txt, vergleicht mit ausgabe.txt)
# Benoetigt: gcc (C99), python3 (nur Standardbibliothek). Laufzeit etwa 5 min, 1 Kern.
set -eu
cd "$(dirname "$0")"
B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
gcc -O2 -std=gnu99 -o "$B/traeger" traeger.c
T="$B/traeger"
OUT=ausgabe_neu.txt
: > "$OUT"
step() { echo "== $*" >> "$OUT"; s=$(date +%s); "$@" >> "$OUT"; echo "   $* : $(( $(date +%s) - s )) s" >&2; }
step "$T" info 5
step "$T" info 7
step "$T" ctrl 5 100 1
step "$T" ctrl 7 100 2
step "$T" invar 5 300
step "$T" invar 7 300
step "$T" lemmaC 5
step "$T" lemmaC 7
step "$T" c1 5 1
step "$T" c1 5 1 1
step "$T" c1 7 0
step "$T" c1 7 0 1
step "$T" h1 5 8 0
step "$T" h1 5 9 0
step "$T" h1 5 8 1
step "$T" h1 5 9 1
step "$T" h1 5 7 2
step "$T" h1 5 8 2
step "$T" h1 7 27 0
step "$T" h1 7 27 1
step "$T" h1 7 27 2
step "$T" h1 7 27 3
step "$T" h2 5 8 0
step "$T" h2 5 9 0
step "$T" h2 5 9 1
step "$T" h2 5 9 2
step "$T" h2 7 10 0
step "$T" h2 7 29 0
step python3 -I algebra.py
step python3 -I shortcode.py
# Pfad des temporaeren Programms aus der Ausgabe entfernen
sed "s|$B/||" "$OUT" > "$B/o" && mv "$B/o" "$OUT"
if [ -f ausgabe.txt ]; then
  if cmp -s ausgabe.txt "$OUT"; then echo "ausgabe_neu.txt identisch mit ausgabe.txt"; rm -f "$OUT"; else echo "ABWEICHUNG gegen ausgabe.txt"; exit 1; fi
fi
