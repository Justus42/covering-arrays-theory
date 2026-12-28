#!/usr/bin/env bash
# Obere MDS-Kante p = 11, Rang 5 im Halbkreuzproblem: alle Rechnungen.
# Aufruf vom Repo-Wurzelverzeichnis oder von hier: bash run_all.sh
# Ausgabe (ohne Zeiten) nach ausgabe.neu, byteweiser Vergleich mit ausgabe.txt.
# Zeiten nach laufzeit.neu.  Zwei Prozesse gleichzeitig; Dauer etwa 25-30 min.
set -euo pipefail
cd "$(dirname "$0")"
here=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
gcc -O2 -std=gnu99 -Wall -Wno-misleading-indentation -Wno-unused-function rang5.c -o "$tmp/rang5"
start=$(date +%s)
{
echo "== 0 Eingaenge: Pruefsummen der Programme dieses Pakets und des Rang-4-Pakets (Astra)"
grep -E ' (rang5\.c|pruefe_raeume\.py|analyse_raeume\.py|run_all\.sh)$' SHA256SUMS | sha256sum -c
(cd ../mds_obere_kante_p11_astra && sha256sum -c SHA256SUMS)
echo "== 1 Selbsttest: Zerlegung modulo L, Forderungsformel gegen direkte Vektorrechnung"
"$tmp/rang5" selbsttest
echo "== 2 Gepflanzte Positivkontrollen der Raumerzeugung"
"$tmp/rang5" kontrolle 600 20 1
"$tmp/rang5" kontrolle 300 4 2
"$tmp/rang5" kontrolle4 31 30 3
"$tmp/rang5" kontrolle4 3 10 4
"$tmp/rang5" kontrolle_gerade 600 10 5
"$tmp/rang5" kontrolle_gruppe 600 10 6
"$tmp/rang5" kontrolle4_gruppe 600 10 7
echo "== 3 Gegenprobe Rang 4 mit Forderungsmasken (nur nichtorthogonale Anker)"
"$tmp/rang5" rang4 2>/dev/null | grep -v '^Anker'
echo "== 4 Rang 5, alle 1664 nichtorthogonalen Ankerbahnen (zwei Prozesse: ungerade, gerade)"
"$tmp/rang5" run 1 2 > "$tmp/ung" 2> "$tmp/ung.err" &
pid=$!
"$tmp/rang5" run 0 2 > "$tmp/ger" 2> "$tmp/ger.err"
wait "$pid"
cat "$tmp/ung" "$tmp/ger"
echo "== 5 Unabhaengige Nachpruefung aller Kandidatenraeume (pruefe_raeume.py)"
python3 -I pruefe_raeume.py "$tmp/ung" "$tmp/ger"
echo "== 6 Strukturanalyse der Kandidatenraeume (analyse_raeume.py)"
python3 -I analyse_raeume.py "$tmp/ung" "$tmp/ger"
echo "== 7 Einzelregeln am Kandidatenraum von Anker 3 (Gradfilter K nur mit K; korrigiert nach Nachtrag 312)"
for r in D G S DSK DGSK; do REGELN=$r "$tmp/rang5" anker 3 | grep -E 'Regeln|^Summe' | sed "s/^/  [$r] /"; done
} > "$here/ausgabe.neu"
end=$(date +%s)
{
echo "Laufzeit run_all.sh: $((end - start)) s Wandzeit ($(nproc) Kerne verfuegbar, hoechstens zwei Prozesse gleichzeitig)"
echo "CPU: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | sed 's/^ //'); gcc $(gcc -dumpfullversion); $(python3 --version)"
echo "Zeit je Anker, Rang 5 (Summe):"
cat "$tmp/ung.err" "$tmp/ger.err" | awk '/^Anker/{s+=$3; n++} END{printf "  %d Anker, %.0f CPU-s\n", n, s}'
} > "$here/laufzeit.neu"
if [ -f "$here/ausgabe.txt" ]; then
  cmp "$here/ausgabe.neu" "$here/ausgabe.txt" && echo "Vergleich mit ausgabe.txt: identisch"
else
  echo "ausgabe.txt fehlt; ausgabe.neu erzeugt"
fi
