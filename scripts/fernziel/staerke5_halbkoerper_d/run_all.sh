#!/usr/bin/env bash
# Rechnungen zu docs/fernziel/STAERKE5_HALBKOERPER_D_OPUS.md.
# Abhaengigkeiten: python3 (nur Standardbibliothek), gcc (C-Standardbibliothek).
# Aufruf aus beliebigem Ordner: ./run_all.sh  (schreibt output.txt neu, Laufzeiten nach laufzeit.txt)
# Laufzeit etwa 4 min auf einem Kern (Intel Xeon 2,1 GHz). Deterministisch: output.txt bytegleich.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
gcc -O2 -o "$tmp/inv_suche" inv_suche.c
: > laufzeit.txt
start=$(date +%s%N)
{
  echo "== Rechnung A: DO-Sektor an der Lage Typ I (do_sektor.py) =="
  python3 do_sektor.py 2>> laufzeit.txt
  echo
  echo "== Rechnung C: Gegenprobe zu inv_suche.c (gegenprobe.py, zweites Verfahren) =="
  python3 gegenprobe.py "$tmp/inv_suche"
  echo
  echo "== Rechnung B: invariante Boegen der Form (inv_suche.c) =="
  echo "   Zeilen 'Bogen' nur bei nicht desarguesschen Ebenen (k >= 1) ausgegeben."
  while read -r lage p n k d; do
    [ -z "$lage" ] && continue
    if [ "$k" = 0 ]; then
      "$tmp/inv_suche" "$lage" "$p" "$n" "$k" "$d" 2>> laufzeit.txt | grep -v '^  Bogen'
    else
      "$tmp/inv_suche" "$lage" "$p" "$n" "$k" "$d" 2>> laufzeit.txt
    fi
  done <<'LISTE'
I 3 3 0 13
I 3 3 1 13
I 3 3 1 2
I 5 3 0 31
I 5 3 1 31
I 3 5 0 121
I 3 5 1 121
I 3 5 2 121
I 3 5 1 22
I 7 3 0 171
I 7 3 1 171
I 7 3 1 57
I 7 3 1 19
I 7 3 1 18
I 11 3 1 133
III 3 3 0 13
III 3 3 1 13
III 5 3 0 31
III 5 3 1 31
III 3 5 1 121
III 7 3 0 171
III 7 3 1 171
III 7 3 1 57
III 7 3 1 19
V 3 3 0 13
V 3 3 1 13
V 3 3 1 2
V 5 3 0 31
V 5 3 1 31
V 3 5 1 121
V 3 5 2 121
V 3 5 1 22
V 7 3 1 171
V 7 3 1 57
V 7 3 1 19
LISTE
} > output.txt
ende=$(date +%s%N)
echo "Wanduhr gesamt: $(( (ende - start) / 1000000 )) ms" >> laufzeit.txt
grep -c "Fehler 0" output.txt | sed 's/^/Zeilen mit "Fehler 0": /'
grep -E "Fehler [1-9]|Abweichungen [1-9]|ABWEICHUNG|ABGEBROCHEN" output.txt || echo "keine Fehler, keine Abweichung, kein Abbruch"
tail -n 1 laufzeit.txt
