#!/bin/sh
# Unabhaengige Nachrechnung zu MDS_OBERE_KANTE_PACKUNGEN_DOT.md §3.2/§3.3 (p=7).
# Optional: Pfad zu Dots Registerverzeichnis (matrices0.txt, matrices1.txt) als $1 fuer den Byte-Vergleich.
set -eu
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cd "$tmp"
c++ -O3 -std=c++17 "$base/indep.cpp" -o indep
./indep
sha256sum mine0.txt mine1.txt
if [ $# -ge 1 ]; then
  for i in 0 1; do cmp "$1/matrices$i.txt" "mine$i.txt" && echo "Register $i byte-identisch"; done
fi
