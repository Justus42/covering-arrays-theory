#!/bin/sh
# Baer-Bruecke (Opus): alle Rechnungen zu docs/fernziel/STAERKE5_BAER_BRUECKE_OPUS.md, Vergleich mit ref/.
# Abhaengigkeiten: C++17-Compiler, sha256sum, diff, sed. Laufzeit ca. 17 min auf einem Kern.
# Ausgaben enthalten keine Zeiten. REF=1 sh run_all.sh schreibt ref/ neu (nur fuer den Autor).
set -eu
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d)
trap 'rm -rf "$w"' 0 1 2 3 15
for p in zeugen ddsuche dichotomie; do c++ -O2 -std=c++17 "$p.cpp" -o "$w/$p"; done
"$w/zeugen" zeugen.txt subsets > "$w/zeugen.txt"
"$w/dichotomie" > "$w/dichotomie.txt"
: > "$w/suche.txt"
run() { echo "### ddsuche $*" >> "$w/suche.txt"; "$w/ddsuche" "$@" >> "$w/suche.txt"; }
run andre:5@2,4 2 300000 7
run andre:11@2,9 2 300000 11
run andre:1@4,5 2 300000 11
run andre:0@0,1 2 300000 11
run andre:3@3,16 2 300000 11
run frei 2 300000 5
run andre:0@0,1 2 100000 5 buendel
run andre:1@4,5 2 100000 5 buendel
run andre:3@3,16 2 100000 5 buendel
run andre:5@2,4 2 100000 5 buendel
run frei 1 300000 5 buendel
grep '^ZEUGE ' "$w/suche.txt" | sed 's/^ZEUGE //' > "$w/konstruiert_zeugen.txt"
"$w/zeugen" "$w/konstruiert_zeugen.txt" > "$w/konstruiert.txt"
if [ "${REF:-0}" = 1 ]; then mkdir -p ref; cp "$w"/*.txt ref/; echo "ref/ neu geschrieben"; exit 0; fi
for f in zeugen dichotomie suche konstruiert_zeugen konstruiert; do diff -u "ref/$f.txt" "$w/$f.txt"; done
echo "Baer-Bruecke: alle Referenzen gleich"
