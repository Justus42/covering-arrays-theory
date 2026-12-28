#!/bin/sh
# Gegenlese Opus zu STAERKE5_NACHBAR_STRUKTUR_DOT: alle Pruefskripte, Vergleich mit ref/.
# Abhaengigkeiten: C++17-Compiler, Python 3 (nur Standardbibliothek), sha256sum, diff.
# Laufzeit ca. 30 s (1 Kern). Eingaben werden nur gelesen.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
cd "$here"
sha256sum -c SHA256SUMS >/dev/null
( cd "$root" && sha256sum -c "$here/INPUTS.sha256" >/dev/null )
w=$(mktemp -d)
trap 'rm -rf "$w"' 0 1 2 3 15
c++ -O2 -std=c++17 katalog_abstand.cpp -o "$w/katalog_abstand"
c++ -O2 -std=c++17 traeger.cpp -o "$w/traeger"
"$w/katalog_abstand" "$root/scripts/fernziel/katalog_spreizungen_49_dot/catalogue49.txt" > "$w/abstand.txt" 2> "$w/abstand_hist.txt"
python3 -I typlisten.py "$w/abstand.txt" "$root/docs/fernziel/STAERKE5_KATALOG49_EINZELNACHBAR_OPUS.md" > "$w/typlisten.txt"
"$w/traeger" 27 > "$w/traeger27.txt"
"$w/traeger" 28 > "$w/traeger28.txt"
"$w/traeger" 28 60 > "$w/traeger28_ohne_Aplus.txt"
python3 -I boegen.py "$root/scripts/fernziel/staerke5_nachbar_struktur_dot/targeted/885.graph" witnesses.txt > "$w/boegen.txt"
for f in abstand abstand_hist typlisten traeger27 traeger28 traeger28_ohne_Aplus boegen; do
  diff -u "ref/$f.txt" "$w/$f.txt"
done
cat "$w/abstand_hist.txt" "$w/typlisten.txt" "$w/traeger27.txt" "$w/traeger28.txt" "$w/boegen.txt"
echo "Gegenlese Nachbarstruktur: alle Referenzen gleich"
