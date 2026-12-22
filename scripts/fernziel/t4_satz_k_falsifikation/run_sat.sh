#!/bin/sh
# SAT-Zertifikate fuer die Kalibrierung (miquelsche Ebenen, ohne Symmetriebrechung).
# Braucht CaDiCaL und drat-trim (nicht im Repo):
#   CADICAL=/pfad/cadical DRAT_TRIM=/pfad/drat-trim ./run_sat.sh
# Getestet mit cadical 601d873c26b9061c6f35a5a39d59a18ed175010e,
# drat-trim 2e3b2dc0ecf938addbd779d42877b6ed69d9a985 (github.com/arminbiere/cadical,
# github.com/marijnheule/drat-trim). Laufzeit etwa 5 min (q=11: 94 s Loeser, 145 s Pruefung).
set -u
cd "$(dirname "$0")"
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
python3 -B make_tables.py "$W"
for q in 3 5 7 9 11; do
  python3 -B arc_sat.py cnf "$W/miq$q.txt" "$W/m$q.cnf"
  printf 'sha256 CNF q=%s: ' "$q"; sha256sum "$W/m$q.cnf" | cut -d' ' -f1
  "$CADICAL" -q "$W/m$q.cnf" "$W/m$q.drat" > "$W/m$q.out"; rc=$?
  printf 'q=%s CaDiCaL: %s (exit %s)\n' "$q" "$(grep '^s ' "$W/m$q.out")" "$rc"
  if [ "$rc" = 10 ]; then
    python3 -B arc_sat.py check "$W/miq$q.txt" "$W/m$q.out"
  elif [ "$rc" = 20 ]; then
    printf 'q=%s drat-trim: %s\n' "$q" "$("$DRAT_TRIM" "$W/m$q.cnf" "$W/m$q.drat" -t 20000 | tr -d '\r' | grep '^s ')"
  fi
done
# q=13: ohne Symmetriebrechung nach 46 min CPU abgebrochen (siehe Bericht).
# Mit Normierung fix3 (Werte auf Erzeugern 0,1,2 = Kreis 0; gerechtfertigt durch die
# Elationsgruppe von L(q), die regulaer auf den Kreisen wirkt):
for q in 11 13; do
  python3 -B arc_sat.py cnf "$W/miq$q.txt" "$W/f$q.cnf" fix3
  printf 'sha256 CNF q=%s fix3: ' "$q"; sha256sum "$W/f$q.cnf" | cut -d' ' -f1
  "$CADICAL" -q "$W/f$q.cnf" "$W/f$q.drat" > "$W/f$q.out"; rc=$?
  printf 'q=%s fix3 CaDiCaL: %s (exit %s)\n' "$q" "$(grep '^s ' "$W/f$q.out")" "$rc"
  printf 'q=%s fix3 drat-trim: %s\n' "$q" "$("$DRAT_TRIM" "$W/f$q.cnf" "$W/f$q.drat" -t 20000 | tr -d '\r' | grep '^s ')"
done
