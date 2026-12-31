#!/bin/sh
# Gegenlese Opus zu Dots "Inkompatible Sterne im Matrixprodukt: Ordnung 49".
# Aufruf: sh run_all.sh   (C++17-Compiler, Python 3; keine Netzwerkzugriffe)
# Laufzeit rund 9 Minuten auf 4 Threads (davon Dots run.sh rund 2 Minuten).
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
sha256sum -c SHA256SUMS >/dev/null
DOT=../staerke5_kompatibles_paar_dot
(cd "$DOT" && sha256sum -c SHA256SUMS >/dev/null)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 -pthread opus_search.cpp -o "$tmp/opus"
"$CXX" -O3 -std=c++17 "$DOT/marks.cpp" -o "$tmp/dotmarks"
out=$tmp/out.txt
{
echo "== Pruefsummen: eigene Dateien und Dots Lieferung OK"
echo "== Literale Kleinkontrollen (checks.py)"
python3 -I checks.py
echo "== Dots Zeilenlisten (nur erzeugt, zum Vergleich)"
"$tmp/dotmarks" 7 "$tmp/d7_14s.rows" 14 simple >/dev/null
"$tmp/dotmarks" 7 "$tmp/d7_13f.rows" 13 >/dev/null
"$tmp/dotmarks" 5 "$tmp/d5_8f.rows" 8 >/dev/null
"$tmp/dotmarks" 5 "$tmp/d5_9f.rows" 9 >/dev/null
echo "== Eigene Hauptrechnung p=7, Ziel 14, einfache Kapazitaet (DD14)"
"$tmp/opus" 7 14 simple "$tmp/d7_14s.rows"
echo "== Eigene Klassenbildung ohne Norm-1-Markierungsreduktion"
"$tmp/opus" 7 14 simple all nodd "$tmp/d7_14s.rows"
echo "== Eigene Verschaerfung p=7, Ziel 13, Fluss (DD13)"
"$tmp/opus" 7 13 flow "$tmp/d7_13f.rows"
echo "== Eigene Verschaerfung p=7, Ziel 12, Fluss (lokales Maximum)"
"$tmp/opus" 7 12 flow
echo "== Positivkontrolle p=7: Filter 14, DD-Ziel 11"
"$tmp/opus" 7 14 simple dd=11
echo "== Kontrolle p=5, Ziel 9 und Ziel 8 (Fluss)"
"$tmp/opus" 5 9 flow "$tmp/d5_9f.rows"
"$tmp/opus" 5 8 flow "$tmp/d5_8f.rows"
echo "== Dots vollstaendiger Pruefer (run.sh)"
sh "$DOT/run.sh" > "$tmp/dot.txt"
tail -n 1 "$tmp/dot.txt"
grep -E '^DD p ' "$tmp/dot.txt"
} > "$out"
if [ -f ref.txt ]; then diff -u ref.txt "$out"; fi
cat "$out"
echo "Gegenlese Opus: alle Pruefungen reproduziert"
