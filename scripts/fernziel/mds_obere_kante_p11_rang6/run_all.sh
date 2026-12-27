#!/usr/bin/env bash
# Obere MDS-Kante p = 11, Rang 6 im Halbkreuzproblem (Dreierrahmen): alle Rechnungen.
# Aufruf vom Repo-Wurzelverzeichnis oder von hier: bash run_all.sh
# Ausgabe (ohne Zeiten) nach ausgabe.neu, byteweiser Vergleich mit ausgabe.txt.  Zeiten nach laufzeit.neu.
# NPROC Prozesse gleichzeitig (Vorgabe 2); die Ausgabe haengt nicht von NPROC ab.  Abschnitte: RANG5=0 bzw. RANG6=0 lassen die langen Laeufe weg.
set -euo pipefail
cd "$(dirname "$0")"
here=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
gcc -O2 -std=gnu99 -Wall -Wno-misleading-indentation -Wno-unused-function rang6.c -o "$tmp/rang6"
start=$(date +%s)
NPROC=${NPROC:-2}
two() {   # NPROC Prozesse fuer Rang $1; Ausgabe unabhaengig von NPROC (Bloecke je Anker sortiert)
  local pids=() i
  for ((i = 0; i < NPROC; i++)); do
    "$tmp/rang6" run "$i" "$NPROC" "$1" > "$tmp/r$1_$i" 2> "$tmp/r$1_$i.err" &
    pids+=($!)
  done
  for i in "${pids[@]}"; do wait "$i"; done
  local files=()
  for ((i = 0; i < NPROC; i++)); do files+=("$tmp/r$1_$i"); done
  python3 -I zusammenfassung.py "${files[@]}" > "$tmp/rang$1.out"
}
{
echo "== 0 Eingaenge: Pruefsummen dieses Pakets und des Rang-5-Pakets"
grep -E ' (rang6\.c|analyse_raeume6\.py|zusammenfassung\.py|run_all\.sh)$' SHA256SUMS | sha256sum -c
(cd ../mds_obere_kante_p11_rang5 && sha256sum -c SHA256SUMS)
echo "== 1 Selbsttest: Zerlegung modulo pi, Rahmenformel gegen direkte Regelrechnung"
"$tmp/rang6" selbsttest
echo "== 2 Gepflanzte Positivkontrollen der Rahmen-Erzeugung"
"$tmp/rang6" kontrolle 6 600 10 1 0
"$tmp/rang6" kontrolle 6 600 10 2 1
"$tmp/rang6" kontrolle 6 600 10 3 2
"$tmp/rang6" kontrolle 6 300 5 4 0
"$tmp/rang6" kontrolle 5 600 10 5 0
"$tmp/rang6" kontrolle 5 600 10 6 1
"$tmp/rang6" kontrolle 5 300 5 7 0
if [ "${RANG5:-1}" != 0 ]; then
echo "== 3 Kontrolle: Rahmen-Erzeugung bei Rang 5, alle 1664 nichtorthogonalen Anker"
two 5
cat "$tmp/rang5.out"
fi
if [ "${RANG6:-1}" != 0 ]; then
echo "== 4 Rang 6, alle 1664 nichtorthogonalen Anker"
two 6
cat "$tmp/rang6.out"
fi
echo "== 5 Unabhaengige Nachpruefung der Kandidatenraeume (analyse_raeume6.py)"
touch "$tmp/rang5.out" "$tmp/rang6.out"
python3 -I analyse_raeume6.py --fixpunkt-g "$tmp/rang5.out" "$tmp/rang6.out"
} > "$here/ausgabe.neu"
end=$(date +%s)
{
echo "Laufzeit run_all.sh: $((end - start)) s Wandzeit ($(nproc) Kerne verfuegbar, $NPROC Prozesse gleichzeitig)"
echo "CPU: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | sed 's/^ //'); gcc $(gcc -dumpfullversion); $(python3 --version)"
for r in 5 6; do
  if [ -f "$tmp/r${r}_0.err" ]; then
    echo "Zeit je Anker, Rang $r (Summe, $NPROC Prozesse):"
    cat "$tmp"/r${r}_*.err | awk '/^Anker/{s+=$3; n++} END{printf "  %d Anker, %.0f CPU-s\n", n, s}'
  fi
done
} > "$here/laufzeit.neu"
if [ -f "$here/ausgabe.txt" ]; then
  cmp "$here/ausgabe.neu" "$here/ausgabe.txt" && echo "Vergleich mit ausgabe.txt: identisch"
else
  echo "ausgabe.txt fehlt; ausgabe.neu erzeugt"
fi
