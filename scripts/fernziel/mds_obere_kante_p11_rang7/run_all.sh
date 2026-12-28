#!/usr/bin/env bash
# Obere MDS-Kante p = 11, Rang 7 im Halbkreuzproblem: U_odd, Regel G im Quotienten W/U_odd,
# Dichteschaetzung fuer Raeume ausserhalb U_odd.  Alle Rechnungen des Berichts
# docs/fernziel/MDS_OBERE_KANTE_P11_RANG7_OPUS.md.
# Aufruf vom Repo-Wurzelverzeichnis oder von hier: bash run_all.sh
# Ausgabe (ohne Zeiten) nach ausgabe.neu, Vergleich mit ausgabe.txt; Zeiten nach laufzeit.neu.
# LANG=0 laesst die langen Abschnitte 4 (Rang 6, Stufe 1, ~0,6 CPU-h) und 8 (Rang 7, exakter
# Fixpunkt, Teilrechnung, ~2,5 CPU-h; Laufzeiten in laufzeit.txt) weg; dann wird nur der Rest mit ausgabe.txt verglichen.
# NPROC (Vorgabe 2) Prozesse fuer Abschnitt 4; die Ausgabe haengt nicht davon ab.
# Jeder nicht behandelte Fall endet mit "ABBRUCH" und Exit-Code 3 (Korrektur K2); set -e und die
# Fehlerweitergabe in par() brechen dann den ganzen Lauf ab.
set -euo pipefail
cd "$(dirname "$0")"
here=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
gcc -O2 -std=gnu99 -Wall -Wno-misleading-indentation -Wno-unused-function quot7.c -o "$tmp/quot7"
Q="$tmp/quot7"
start=$(date +%s)
NPROC=${NPROC:-2}
LANG_=${LANG:-1}
# par <modus> <anker> <teile>: <teile> Prozesse "quot7 <modus> <anker> i <teile>", hoechstens NPROC gleichzeitig
par() {
  local mode=$1 k=$2 n=$3 i pids=() files=()
  for ((i = 0; i < n; i++)); do
    "$Q" "$mode" "$k" "$i" "$n" > "$tmp/$mode.$k.$i" 2> "$tmp/$mode.$k.$i.err" &
    pids+=($!)
    if (( ${#pids[@]} >= NPROC )); then wait "${pids[0]}"; pids=("${pids[@]:1}"); fi
  done
  for i in "${pids[@]}"; do wait "$i"; done
  for ((i = 0; i < n; i++)); do files+=("$tmp/$mode.$k.$i"); done
  python3 -I zusammenfassung7.py "${files[@]}"
}
{
echo "== 0 Eingaenge: Pruefsummen"
grep -E ' (quot7\.c|pruefe7\.py|zusammenfassung7\.py|run_all\.sh)$' SHA256SUMS | sha256sum -c
echo "== 1 Quotient W/U_odd(3), Anker in U_odd, Deckung der Ankerforderungen in U_odd"
"$Q" klassen 3 5 7 9
"$Q" ankerliste
"$Q" deckung 3 5 7 9
echo "== 2 Stuetzen der Ankerziele je Faser (Lemma Q): alle 550 Ziele, Ziel D=(2,3), t=1/2 einzeln"
"$Q" ziele 3
"$Q" ziele 3 19 6
echo "== 3 Unabhaengige Nachpruefung (pruefe7.py)"
python3 -I pruefe7.py 06AAA784092 904893A3A37 028336016A5 A1336360968
if [ "$LANG_" != 0 ]; then
echo "== 4 Rang 6: Stufe 1 (reiner U_odd-Fixpunkt mit Faserblockade) fuer alle Punkte von PG(3,11), Anker 3"
par lokal6 3 "$NPROC"
fi
echo "== 5 Rang 7: Stufe 1 und Stufe 2 an Geraden (jede 825. Bahn)"
"$Q" lokal7 3 0 825 | grep -v '^Summe'
STUFE=2 "$Q" lokal7 3 0 825 | grep -v '^Summe'
echo "== 6 Rang 7: exakter G-Fixpunkt an Beispielen (Gerade ueber U_odd; zwei Raeume ohne U_odd)"
"$Q" fix 3 5 700
"$Q" fixh 3 06AAA784092 904893A3A37
"$Q" fixh 3 028336016A5 A1336360968
echo "== 7 Dichte: zufaellige Raeume durch das Ankerpaar, ungedeckte Ankerforderungen"
for k in 3 50 300 1000; do "$Q" dichte "$k" 7 1000 "$k"; done
for k in 3 50; do "$Q" dichte "$k" 6 2000 "$k"; done
"$Q" dichte 3 8 100 3
echo "== 7a Startdichte: Anteil sofort an G fallender Paare (zufaellig durch L / ueber U_odd)"
"$Q" start 3 6 20 50 1 0
"$Q" start 3 6 20 50 1 1
"$Q" start 3 7 10 50 1 0
"$Q" start 3 7 10 50 1 1
"$Q" start 3 8 3 30 1 0
"$Q" start 3 8 3 30 1 1
if [ "$LANG_" != 0 ]; then
echo "== 8 Rang 7: exakter G-Fixpunkt fuer jede 5. Geradenbahn ueber U_odd ohne die Geraden mit |P| = 5760 (Teilrechnung), Anker 3"
# Stichprobe: Bahnvertreter Nr. 0 und 5 mod 10 in der festen Aufzaehlung (NURSTAT liefert e und |P|).
# Die 5 Geraden mit |P| = 5760 (e = 0, 1330, 2571, 14753, 14907) sind ausgenommen: e = 0 lief 30 CPU-min,
# e = 2571 rund 11 CPU-min ohne Ergebnis; die drei anderen nicht gestartet (Bericht §4.3).
NURSTAT=1 "$Q" rang7 3 0 10 > "$tmp/st.0"
NURSTAT=1 "$Q" rang7 3 5 10 > "$tmp/st.5"
cat "$tmp/st.0" "$tmp/st.5" | awk '/^STAT/ && $6 < 5760 {sub("e=", "", $2); print $2}' | sort -n > "$tmp/r7.e"
echo "Stichprobe: $(grep -c '^STAT' "$tmp/st.0" "$tmp/st.5" | awk -F: '{s += $2} END {print s}') Bahnvertreter, davon $(wc -l < "$tmp/r7.e") mit |P| < 5760 gerechnet"
RANG7E=$(awk 'NR % 2 == 1' "$tmp/r7.e" | paste -sd,) "$Q" rang7 3 0 1 > "$tmp/r7.0" 2> "$tmp/r7.0.err" &
p0=$!
RANG7E=$(awk 'NR % 2 == 0' "$tmp/r7.e" | paste -sd,) "$Q" rang7 3 0 1 > "$tmp/r7.5" 2> "$tmp/r7.5.err" &
p5=$!
wait "$p0"; wait "$p5"
python3 -I zusammenfassung7.py "$tmp/r7.0" "$tmp/r7.5"
fi
} > "$here/ausgabe.neu"
end=$(date +%s)
{
echo "Laufzeit run_all.sh: $((end - start)) s Wandzeit ($(nproc) Kerne verfuegbar, NPROC=$NPROC, LANG=$LANG_)"
echo "CPU: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | sed 's/^ //'); gcc $(gcc -dumpfullversion); $(python3 --version)"
} > "$here/laufzeit.neu"
if [ "$LANG_" != 0 ]; then
  cmp "$here/ausgabe.neu" "$here/ausgabe.txt" && echo "Vergleich mit ausgabe.txt: identisch"
else
  # nur die kurzen Abschnitte vergleichen
  awk '/^== 4 /{s=1} /^== 5 /{s=0} /^== 8 /{s=1} !s' "$here/ausgabe.txt" > "$tmp/kurz.txt"
  cmp "$here/ausgabe.neu" "$tmp/kurz.txt" && echo "Vergleich (ohne Abschnitte 4 und 8) mit ausgabe.txt: identisch"
fi
