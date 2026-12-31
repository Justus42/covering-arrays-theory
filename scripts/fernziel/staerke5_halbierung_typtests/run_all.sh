#!/bin/sh
# Vollständige Reproduktion: Listen (Dots Erzeugung) + unabhängige Kontrolle, exakte Paarbahnen,
# Positivkontrolle, Dickson-Vergleich auf Dots Dateien (mit/ohne Hall-Vorfilter), Satz-DL-Test
# für {1,2,3} und {1,2,5}/{1,2,6}. Referenzen ohne Zeiten in ref/. Laufzeit mit SHARDS=4:
# etwa 45 min Wand (gut 2,5 CPU-Stunden), höchstens SHARDS einzelthreadige Prozesse.
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
DOT="$ROOT/../staerke5_dickson_anfang_dot"
export PYTHONSAFEPATH=1
sha256sum -c SHA256SUMS >/dev/null
(cd "$DOT" && sha256sum -c SHA256SUMS >/dev/null)
cmp "$ROOT/geom.hpp" "$DOT/geom.hpp"
SH=${SHARDS:-4}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp "$ROOT"/*.cpp "$ROOT"/*.hpp "$ROOT"/*.py "$TMP"/
cp "$DOT/fullcharts.cpp" "$TMP/dot_fullcharts.cpp"
cp "$DOT/fold.cpp" "$TMP/dot_fold.cpp"
cd "$TMP"
cmpref() { cmp "$1" "$ROOT/ref/$2.txt"; printf '%s: identisch\n' "$2"; }
CXX=${CXX:-c++}
CXXFLAGS=${CXXFLAGS:--O3}
for f in lists listcheck pairs typtest posctl dot_fullcharts dot_fold; do
 "$CXX" $CXXFLAGS -std=c++17 "$f.cpp" -o "$f"
done
# shardrun <name> <ab> <q> <pairs> <modus> [ph]
shardrun() {
 n=$1; s=0; pids=""
 while [ "$s" -lt "$SH" ]; do
  ./typtest "$2" "$3" "$4" "$s" "$SH" 200000 "$5" "${6:-noph}" > "$n.s$s" & pids="$pids $!"
  s=$((s+1))
 done
 for p in $pids; do wait "$p"; done
 python3 merge.py "$n" "$n".s* > "$n.out"
}
# 1. Listen je Typ (Dots Erzeugung) und unabhängige Kontrolle
: > lists.out; for t in 0 1 2; do ./lists "$t" >> lists.out; done
cmpref lists.out lists
: > listcheck.out; for t in 0 1 2; do ./listcheck "$t" >> listcheck.out; done
cmpref listcheck.out listcheck
# 2. exakte simultane Paarbahnen
: > pairs.out; for t in 0 1 2; do ./pairs "ab$t.txt" "pairs$t.txt" >> pairs.out; done
cmpref pairs.out pairs
python3 counting.py > counting.out
cmpref counting.out counting
# 3. Positivkontrolle (Kegelschnitt, künstliche Gutmarkierung)
./posctl > posctl.out
cmpref posctl.out posctl
# 4. Dickson: Dots Dateien, mit Hall-Vorfilter (und PH-Messung) und ohne Filter; eigene Listen
./dot_fullcharts > /dev/null; ./dot_fullcharts arbitrary > /dev/null; ./dot_fold abfull.txt > /dev/null
shardrun dickson_dot abfull.txt qfull.txt full-pairs.txt filter ph
cmpref dickson_dot.out dickson_dot
shardrun dickson_dot_nofilter abfull.txt qfull.txt full-pairs.txt nofilter
cmpref dickson_dot_nofilter.out dickson_dot_nofilter
shardrun dickson_own ab2.txt q2.txt pairs2.txt filter ph
cmpref dickson_own.out dickson_own
python3 capcheck.py ab2.txt abflags2.txt dickson_own.out > caps_dickson.out
cmpref caps_dickson.out caps_dickson
# 5. die beiden offenen Homotypen
shardrun typ123 ab0.txt q0.txt pairs0.txt filter ph
cmpref typ123.out typ123
python3 capcheck.py ab0.txt abflags0.txt typ123.out > caps_typ123.out
cmpref caps_typ123.out caps_typ123
# gedeckelte Fälle zusätzlich mit Knotendeckel 5e7 nachrechnen
grep '^CAP' typ123.out | while read -r _ i j k; do
 ./typtest ab0.txt q0.txt pairs0.txt 0 1 50000000 filter noph 11 "only:$i:$j:$k" | sed "s/^STATS/CAP $i $j $k:/"
done > capdeep_typ123.out
cmpref capdeep_typ123.out capdeep_typ123
shardrun typ125 ab1.txt q1.txt pairs1.txt filter ph
cmpref typ125.out typ125
python3 capcheck.py ab1.txt abflags1.txt typ125.out > caps_typ125.out
cmpref caps_typ125.out caps_typ125
printf '%s\n' 'Alle Referenzen identisch; Satz DL für {1,2,3} und {1,2,5}/{1,2,6}: kein Treffer.'
