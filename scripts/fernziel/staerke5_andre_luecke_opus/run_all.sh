#!/bin/sh
# Stärke 5, Ordnung 49 – André-Lücke 16 <= s <= 30: Satz DL für alle gemischten halbierten
# Typtripel (15 neue Kombinationen), Regression gegen Dickson (Nachtrag 407/413), Suchraumzahlen
# der niedrigen Typen (Burnside), homogene Tests niedriger Sterne mit kleinem Träger, Zählungen.
#
# Aufruf:  sh run_all.sh           vollständiger Lauf
#          sh run_all.sh --teil    Teilprüfung: alles außer den großen DL-Läufen; diese nur als
#                                  Stichprobe (Shard 0 von 100 je Kombination)
# Umgebung: SHARDS (Prozesse, Standard 2), CXX, CXXFLAGS (Standard -O3 -march=native).
# Laufzeit (gemessen, 4 Kerne mit AVX-512): voll mit SHARDS=4 63 min Wand (höchstens 4,2 CPU-h),
#   mit SHARDS=2 auf 2 Kernen etwa 2 h; Teilprüfung 7 min (läuft auf einem Kern, < 15 min auf 2).
# Ohne AVX-512 läuft ein gleichwertiger skalarer Zweig (Ergebnisse identisch, etwa doppelte Zeit).
# Referenzen in ref/ enthalten keine Zeiten und hängen nicht von SHARDS ab (merge.py sortiert).
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
OLD="$ROOT/../staerke5_halbierung_typtests"
DOT="$ROOT/../staerke5_dickson_anfang_dot"
export PYTHONSAFEPATH=1
MODE=voll
[ "${1:-}" = "--teil" ] && MODE=teil
[ "${REFGEN:-0}" = 1 ] || sha256sum -c SHA256SUMS >/dev/null
(cd "$OLD" && sha256sum -c SHA256SUMS >/dev/null)
(cd "$DOT" && sha256sum -c SHA256SUMS >/dev/null)
cmp "$OLD/geom.hpp" "$DOT/geom.hpp"
SH=${SHARDS:-2}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp "$ROOT"/*.cpp "$ROOT"/*.py "$TMP"/
for f in geom.hpp search.hpp lists.cpp pairs.cpp posctl.cpp merge.py; do cp "$OLD/$f" "$TMP/"; done
cd "$TMP"
# REFGEN=1 schreibt die Referenzen neu (nur für den Autorenlauf), sonst Vergleich
cmpref() {
 if [ "${REFGEN:-0}" = 1 ]; then cp "$1" "$ROOT/ref/$2.txt"; printf '%s: geschrieben\n' "$2"; return; fi
 cmp "$1" "$ROOT/ref/$2.txt"; printf '%s: identisch\n' "$2"; }
CXX=${CXX:-c++}
CXXFLAGS=${CXXFLAGS:--O3 -march=native}
for f in lists lists2 pairs mpairs fixcount dltest posctl; do
 "$CXX" $CXXFLAGS -std=c++17 "$f.cpp" -o "$f"
done
# 1. Zählungen (Typklassen, DA12 typfrei, Resttafel)
python3 zaehlung.py > zaehlung.out
cmpref zaehlung.out zaehlung
# 2. Listen: halbierte Typen (lists.cpp aus Nachtrag 413), niedrige Typen mit dominantem (D)
#    und kleinem (S) Träger
: > lists.out; for t in 0 1 2; do ./lists "$t" >> lists.out; done
for x in "u12D 3,4,5,6" "u12S 1,2" "u13D 2,4,5,6" "u13S 1,3" "u34D 1,2,5,6" "u34S 3,4"; do
 set -- $x; ./lists2 "$1" "$2" >> lists.out
done
cmpref lists.out lists
# 3. Suchraumgrößen (Burnside) für alle A/B-Familien
for f in ab0 ab1 ab2 q0 q1 q2 ab_u12D ab_u12S ab_u13D ab_u13S ab_u34D ab_u34S; do ./fixcount "$f.txt" > "fix_$f.txt"; done
for u in 12 13 34; do ./fixcount "q_u${u}D.txt" > "fix_q_u$u.txt"; done
python3 suchraum.py > suchraum.out
cmpref suchraum.out suchraum
# 4. explizite Paarbahnen (Dateien für dltest)
: > pairs.out
for t in 0 1 2; do ./pairs "ab$t.txt" "pairs$t.txt" >> pairs.out; done
./mpairs ab0.txt ab1.txt mp01.txt >> pairs.out
./mpairs ab2.txt ab0.txt mp20.txt >> pairs.out
./mpairs ab2.txt ab1.txt mp21.txt >> pairs.out
for u in 12 13 34; do
 ./mpairs "ab_u${u}S.txt" "ab_u${u}S.txt" "mpu${u}SS.txt" >> pairs.out
 ./mpairs "ab_u${u}S.txt" "ab_u${u}D.txt" "mpu${u}SD.txt" >> pairs.out
done
cmpref pairs.out pairs
# 5. Positivkontrolle (Nachtrag 413) und Regression: Dickson homogen mit dltest
./posctl > posctl.out
cmpref posctl.out posctl
./dltest ab2.txt ab2.txt q2.txt pairs2.txt 0 1 > dickson.out
cmpref dickson.out dickson
python3 capcheck2.py ab2.txt abflags2.txt ab2.txt abflags2.txt dickson.out > caps_dickson.out
cmpref caps_dickson.out caps_dickson
# 6. DL für alle gemischten halbierten Typtripel (A-Typ, B-Typ, Paardatei, Q-Typ)
COMBOS="m00q1:0:0:pairs0:1 m00q2:0:0:pairs0:2 m11q0:1:1:pairs1:0 m11q2:1:1:pairs1:2
m22q0:2:2:pairs2:0 m22q1:2:2:pairs2:1 m01q0:0:1:mp01:0 m01q1:0:1:mp01:1 m01q2:0:1:mp01:2
m20q0:2:0:mp20:0 m20q1:2:0:mp20:1 m20q2:2:0:mp20:2 m21q0:2:1:mp21:0 m21q1:2:1:mp21:1 m21q2:2:1:mp21:2"
# lauf <name> <abA> <abB> <q> <pairs> <nshards gesamt> <shards: Liste>
lauf() {
 n=$1; pids=""
 for s in $7; do ./dltest "$2" "$3" "$4" "$5" "$s" "$6" > "$n.s$s" & pids="$pids $!"; done
 for p in $pids; do wait "$p"; done
 python3 merge.py "$n" "$n".s* > "$n.out"; rm -f "$n".s*
}
shardlist() { i=0; l=""; while [ "$i" -lt "$SH" ]; do l="$l $i"; i=$((i+1)); done; echo "$l"; }
for c in $COMBOS; do
 IFS=: read -r n a b pf qq <<EOF
$c
EOF
 if [ "$MODE" = teil ]; then
  ./dltest "ab$a.txt" "ab$b.txt" "q$qq.txt" "$pf.txt" 0 100 > "$n.s0"
  python3 merge.py "$n" "$n.s0" > "$n.teil"; cmpref "$n.teil" "teil_$n"
 else
  lauf "$n" "ab$a.txt" "ab$b.txt" "q$qq.txt" "$pf.txt" "$SH" "$(shardlist)"
  cmpref "$n.out" "$n"
  python3 capcheck2.py "ab$a.txt" "abflags$a.txt" "ab$b.txt" "abflags$b.txt" "$n.out" > "caps_$n.out"
  cmpref "caps_$n.out" "caps_$n"
 fi
done
# 7. Niedrige Sterne, homogen, Anker mit kleinem Träger: (S,S) und (S,D), Drittstern gleicher Typ
for u in 12 13 34; do
 for c in SS SD; do
  B=S; [ "$c" = SD ] && B=D
  n="low_u${u}$c"
  if [ "$MODE" = teil ]; then
   ./dltest "ab_u${u}S.txt" "ab_u${u}$B.txt" "q_u${u}D.txt" "mpu${u}$c.txt" 0 100 > "$n.s0"
   python3 merge.py "$n" "$n.s0" > "$n.teil"; cmpref "$n.teil" "teil_$n"
  else
   lauf "$n" "ab_u${u}S.txt" "ab_u${u}$B.txt" "q_u${u}D.txt" "mpu${u}$c.txt" "$SH" "$(shardlist)"
   cmpref "$n.out" "$n"
   python3 capcheck2.py "ab_u${u}S.txt" "abflags_u${u}S.txt" "ab_u${u}$B.txt" "abflags_u${u}$B.txt" "$n.out" > "caps_$n.out"
   cmpref "caps_$n.out" "caps_$n"
  fi
 done
done
printf 'Modus %s: alle Referenzen identisch.\n' "$MODE"
