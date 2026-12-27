#!/usr/bin/env bash
# Gegenlese P11 (Astra) und Hall-Nachbarn (Dot): alle eigenen Pruefungen.
# Aufruf vom Repo-Wurzelverzeichnis oder von hier: bash run_all.sh
# Ausgabe deterministisch nach ausgabe.neu; Vergleich mit ausgabe.txt.
set -euo pipefail
cd "$(dirname "$0")"
here=$(pwd)
astra=../mds_obere_kante_p11_astra
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
{
echo "== Eingaenge: Pruefsummen der gegengelesenen Pakete"
(cd "$astra" && sha256sum -c SHA256SUMS)
(cd ../staerke5_hall_nachbarn_dot && sha256sum -c SHA256SUMS)
echo "== A1 Paarbahnen (astra_bahnen.c)"
gcc -O2 -std=c99 -Wall astra_bahnen.c -o "$tmp/bahnen"
"$tmp/bahnen"
echo "== A2 Astras rank.cpp neu gerechnet (Reproduktion, zwei Prozesse)"
g++ -std=c++17 -O3 -march=native "$astra/rank.cpp" -o "$tmp/rank"
"$tmp/rank" 0 > "$tmp/odd" 2> "$tmp/a" &
pid=$!
"$tmp/rank" 1 > "$tmp/even" 2> "$tmp/b"
wait "$pid"
cat "$tmp/odd" "$tmp/even"
echo "== A3 Rang-4-Stichproben (astra_rang4.py): Ueberlebende und Monomraeume"
python3 -I astra_rang4.py "$tmp/a" "$tmp/b"
echo "== A4 unabhaengige Raumerzeugung fuer Ankerbahnen (astra_anker.c)"
gcc -O2 -std=gnu99 -Wall astra_anker.c -o "$tmp/anker"
"$tmp/anker" 1 2 3 31 900 1835
echo "== D1 Dot: Algebra, Kontrollen, Einzelnachbarsuche ohne Symmetriereduktion (dot_nachbar.c)"
gcc -O2 -std=c99 -Wall dot_nachbar.c -o "$tmp/nachbar"
"$tmp/nachbar"
echo "== D2 Dot: Regulus-Gegenprobe, Normierungsgruppe, Maskenklassen (dot_regulus.py)"
python3 -I dot_regulus.py
} > "$here/ausgabe.neu"
if [ -f "$here/ausgabe.txt" ]; then
  cmp "$here/ausgabe.neu" "$here/ausgabe.txt" && echo "Vergleich mit ausgabe.txt: identisch"
else
  echo "ausgabe.txt fehlt; ausgabe.neu erzeugt"
fi
