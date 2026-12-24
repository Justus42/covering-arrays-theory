#!/bin/sh
# STAERKE5-BUESCHEL, Langlauf Ordnung 27 (ausserhalb von run_all.sh): Bueschel |T| an der Fahne (P, Ferngerade)
# der Translationsebenen tw27, tw27op (Halbkoerper, ohne Gruppe: P = inf, 0, 1 nach bahnen.py) und gandre27a/b
# (verallgemeinerte Andre-Ebenen, alle 28 Punkte, Gruppe der Ordnung 26).  8 Teillaeufe, je etwa 30-40 min,
# 4 parallel.  Ausgabe: lauf27_output.txt (bytegleich reproduzierbar; Laufzeiten auf stderr).
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/ptsuche" ptsuche.c
python3 -B bahnen.py > "$W/0_bahnen.txt"
printf '%s\n' "1 tw27 inf" "2 tw27 0" "3 tw27 1" "4 tw27op inf" "5 tw27op 0" "6 tw27op 1" "7 gandre27a" "8 gandre27b" |
  xargs -P 4 -L 1 sh -c 'i=$1; shift; s=$(date +%s); python3 -B treiber.py "'"$W"'/ptsuche" "$@" > "'"$W"'/$i.txt"; echo "Teillauf $i ($*): $(( $(date +%s) - s )) s" >&2' sh
cat "$W/0_bahnen.txt" "$W"/[1-8].txt | grep -v '^  N(w)' > lauf27_output.txt
echo fertig >&2
