#!/bin/sh
# STAERKE5-S, Langlaeufe zu Satz W (wsuche, Normierung M(e_0) = 0), je Einzelrechnung Zeitgrenze 3300 s.
# Mit 4 Kernen: GF(3^6) x^10 etwa 32 min, GF(5^5) x^6 etwa 30-40 min, Ganley/Cohen-Ganley/Dickson 729 je etwa 30 min.
# Ausgabe auf stdout bytegleich zu lang_output.txt; Laufzeiten und Knotenzahlen gehen auf stderr.
# Eine Zeile "ABBRUCH" heisst: Zeitgrenze erreicht, kein Ergebnis fuer diesen Fall.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/wsuche" wsuche.c -lpthread

echo "== L. Satz W vollstaendig, Langlaeufe =="
for a in "koerper 3 6 2" "koerper 5 5 1" "ganley 3" "cg 3" "dickson 3 3 1"; do
  if ! timeout 3300 "$W/wsuche" $a 4; then echo "ABBRUCH: $a (Zeitgrenze 3300 s oder Fehler)"; fi
done
