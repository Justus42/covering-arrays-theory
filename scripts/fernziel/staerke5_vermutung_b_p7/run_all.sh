#!/bin/sh
# Vermutung B als Matchingproblem (Opus): Rechnungen zu docs/fernziel/STAERKE5_VERMUTUNG_B_P7_OPUS.md, Vergleich mit ref/.
# Abhaengigkeiten: C++17-Compiler, sha256sum, diff. Ausgaben enthalten keine Zeiten.
# Standardlauf ca. 15 min auf einem Kern. FULL=1 zusaetzlich: die beiden exakten Laeufe p = 5 (zusammen mehrere Stunden). REF=1 schreibt ref/ neu (nur fuer den Autor).
set -eu
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d)
trap 'rm -rf "$w"' 0 1 2 3 15
c++ -O2 -std=c++17 paare.cpp -o "$w/paare"
x="$w/paare"
{ "$x" verify 3; "$x" verify 5; "$x" verify 7; } > "$w/verify.txt"
"$x" evalda 7 ../staerke5_baer_bruecke/zeugen.txt > "$w/zeugen13.txt"
"$x" exact 3 0 2>/dev/null > "$w/exakt_p3.txt"
{ "$x" knuth 7 11 100000 11; "$x" knuth 7 6 100000 6; "$x" knuth 5 5 100000 5; } > "$w/knuth.txt"
{ "$x" sym 5 4 1 -1; "$x" sym 7 6 1 -1; "$x" sym 7 3 33 2000000 3; "$x" sym 7 2 5 3000000; } 2>/dev/null > "$w/sym.txt"
"$x" ziel 7 6 20261228 400 1000000 2>/dev/null > "$w/ziel.txt"
"$x" heur 7 12 5000 0 3 2>/dev/null > "$w/heur.txt"
{ "$x" eval 7 zeugen_paare_p7.txt; "$x" ext 7 zeugen_paare_p7.txt; "$x" eval 5 zeugen_paare_p5.txt; "$x" ext 5 zeugen_paare_p5.txt; } > "$w/zeugen_paare.txt"
"$x" symlns 7 0 6 200 1000000 zeugen_paare_p7.txt 2>/dev/null > "$w/symlns.txt"
files="verify zeugen13 exakt_p3 knuth sym ziel heur zeugen_paare symlns"
if [ "${FULL:-0}" = 1 ]; then
  "$x" exact 5 5 2>/dev/null > "$w/exakt_p5.txt"
  "$x" exact 5 6 2>/dev/null > "$w/exakt_p5_ziel6.txt"
  files="$files exakt_p5 exakt_p5_ziel6"
fi
if [ "${REF:-0}" = 1 ]; then mkdir -p ref; for f in $files; do cp "$w/$f.txt" ref/; done; echo "ref/ neu geschrieben"; exit 0; fi
for f in $files; do diff -u "ref/$f.txt" "$w/$f.txt"; done
echo "Vermutung B p=7: alle Referenzen gleich ($files)"
