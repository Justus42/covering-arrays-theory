#!/usr/bin/env bash
# Gegenlese-Pruefskripte Helium (STAERKE5_HALL_OPUS + MDS_QUOTIENTEN_KOPPLUNG_DOT).
# Reproduziert deterministisch alle algebraischen Checks, Befund T25 (alle 8 Bahnen
# Hall(25) + Positivkontrolle PG(2,25)), Kern K25 (+ alle 11 Streichungen), sowie
# Stichproben zu Dots §4.1 (Klassen 0, 7 = Hall, und Kontrolle 83).
# Aufruf: ./run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT

gcc -O3 -std=c11 -o "$W/dd_cone" dd_cone.c
gcc -O3 -std=c11 -o "$W/verify_couple" verify_couple.c

HALL_PY="../staerke5_hall/hall.py"
MKPAIR_PY="../mds_kopplung_dot/mkpair.py"
C25_TXT="../mds_kopplung_dot/c25.txt"

{
  python3 verify_algebra.py

  echo "== 6. Befund T25 (eigener Kegel-Solver dd_cone.c, alle 8 Paarbahnen Hall(25)) =="
  for pr in "0 1" "0 3" "0 4" "0 5" "0 20" "20 21" "20 22" "20 23"; do
    python3 "$HALL_PY" 5 pair $pr > "$W/in.txt"
    echo "Paar $pr:"
    "$W/dd_cone" 1 < "$W/in.txt"
  done
  echo "Positivkontrolle PG(2,25) Paar 0 3:"
  python3 "$HALL_PY" 5 pair 0 3 regular > "$W/reg.txt"
  "$W/dd_cone" 10 < "$W/reg.txt"

  echo "== 7. Kern K25 (Paar 0 1, 1 Baer [22] + 11 geerbte, jede Streichung loesbar) =="
  python3 "$HALL_PY" 5 pair 0 1 > "$W/h01.txt"
  KERN="5 11 2 9 4 10 22 17 6 1 8 15"
  { cat "$W/h01.txt"; echo "12 $KERN"; } > "$W/k.txt"
  echo "Kern:"
  "$W/dd_cone" 1 < "$W/k.txt" | grep '^sols='
  for drop in 5 11 2 9 4 10 17 6 1 8 15; do
    SUB=""
    for x in $KERN; do
      [ "$x" = "$drop" ] && continue
      SUB="$SUB $x"
    done
    { cat "$W/h01.txt"; echo "11$SUB"; } > "$W/ksub.txt"
    RES=$("$W/dd_cone" 1 < "$W/ksub.txt" | grep '^sols=')
    echo "ohne $drop: $RES"
  done

  echo "== 8. Vollstaendige Nachrechnung Dot §4.1 (Kegel-Solver + unabhaengiger Quotiententest, alle 20 Klassen) =="
  TOT_R=0; TOT_P=0; TOT_E=0; TOT_S=0; TOT_A=0; TOT_ED=0
  for cid in $(awk '$1!=83{print $1}' "$C25_TXT"); do
    python3 "$MKPAIR_PY" 5 "fable:$C25_TXT:$cid" 25 0 | awk 'NR==1{print; next} {print $1, "u", $2, $3, $4, $5}' > "$W/c$cid.in"
    DLINE=$("$W/dd_cone" 1 "$W/c$cid.rec" < "$W/c$cid.in" | grep '^sols=')
    CLINE=$("$W/verify_couple" "$W/c$cid.rec")
    echo "Klasse $cid: $DLINE | $CLINE"
    eval "$(echo "$CLINE" | sed -E 's/records=([0-9]+) pair4=([0-9]+) empty=([0-9]+) singleton=([0-9]+) AC=([0-9]+) edges=([0-9]+)/r=\1 p4=\2 em=\3 si=\4 ac=\5 ed=\6/')"
    TOT_R=$((TOT_R + r)); TOT_P=$((TOT_P + p4)); TOT_E=$((TOT_E + em))
    TOT_S=$((TOT_S + si)); TOT_A=$((TOT_A + ac)); TOT_ED=$((TOT_ED + ed))
  done
  echo "TOTAL: records=$TOT_R pair4=$TOT_P empty=$TOT_E singleton=$TOT_S AC=$TOT_A edges=$TOT_ED"
  python3 "$MKPAIR_PY" 5 "fable:$C25_TXT:83" 25 0 | awk 'NR==1{print; next} {print $1, "u", $2, $3, $4, $5}' > "$W/c83.in"
  echo "Kontrolle Klasse 83 (PG(2,25)):"
  "$W/dd_cone" 10 < "$W/c83.in"

  echo "== 9. Stichprobe Satz R1 (Rang 1, p=5: dd, dh, 4x hh, K=10/11/12) =="
  gcc -O3 -std=c11 -o "$W/rank1" ../staerke5_hall/rank1.c
  echo "dd:" $(python3 ../staerke5_hall/rank1in.py 5 | "$W/rank1" 1 0 | grep '^sols=')
  echo "dh:" $(python3 ../staerke5_hall/rank1in.py 5 0 | "$W/rank1" 1 0 | grep '^sols=')
  for pr in "0 1" "0 3" "0 4" "0 5"; do
    echo "hh ($pr):" $(python3 ../staerke5_hall/rank1in.py 5 $pr | "$W/rank1" 1 0 | grep '^sols=')
  done
  for K in 10 11 12; do
    echo "first $K:" $(python3 ../staerke5_hall/rank1in.py 5 first $K | "$W/rank1" 1 0 | grep '^sols=')
  done

  echo "== Ende =="
} | tee output.txt
