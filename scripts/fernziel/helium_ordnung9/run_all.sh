#!/usr/bin/env bash
# Reproduzierbares Gesamtskript fuer Teil B: lokale Reinheit in den Ebenen der Ordnung 9.
# Ausserhalb der Stufen, ungeprueft, kein Status.
#
# Abhaengigkeiten: gcc, python3 (nur Standardbibliothek).
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

t0=$(date +%s.%N)

echo "=== [0] Kompilieren ==="
gcc -O3 -Wall -o "$WORK/bueschel" "$HERE/bueschel.c"

echo "=== [1] Ebenen, Kollineationsgruppen (Schreier-Sims) und minimale Lagenbahnen ==="
python3 -B "$HERE/ebenen9.py" info
python3 -B "$HERE/ebenen9.py" write "$WORK/planes"

echo "=== [2] Vollstaendige q-Bueschel-Pruefung an allen sichtbaren Punkten aller Lagenbahnen ==="
for name in pg5 pg9 hall9 hall9d hughes9; do
  echo "-- $name --"
  while read -r V a b sz; do
    echo "Bahnlaenge $sz:"
    if [[ "$name" == "hall9" && "$V" == "81" && "$a" == "0" && "$b" == "1" ]]; then
      "$WORK/bueschel" "$WORK/planes/$name.txt" "$V" "$a" "$b" --witness --max-ext -1
    else
      "$WORK/bueschel" "$WORK/planes/$name.txt" "$V" "$a" "$b" --witness --max-ext 50
    fi
  done < "$WORK/planes/$name.lagen"
done

echo "=== [3] Unabhaengige Python-Gegenpruefung (Nr. 374 & Cliquensuche) ==="
python3 -B "$HERE/check_indep.py" "$WORK/planes"

t1=$(date +%s.%N)
elapsed=$(python3 -c "print(f'{$t1 - $t0:.2f}')")
echo "=== FERTIG (Laufzeit: ${elapsed} s) ==="
