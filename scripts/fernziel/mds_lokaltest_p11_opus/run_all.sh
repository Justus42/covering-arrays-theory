#!/bin/bash
# Reproduktion von docs/fernziel/MDS_LOKALTEST_P11_OPUS.md.
# Umgebung: KISSAT, CADICAL, DRATTRIM (Pfade zu den Binaries), python3, g++.
# Standardlauf: alle entschiedenen Aussagen (UNSAT mit DRAT + drat-trim,
# SAT mit unabhaengigem Pruefer), Vergleich mit reference.txt.
# FULL=1: zusaetzlich die offenen Faelle mit den Zeitbudgets aus laufzeit.txt.
set -u
cd "$(dirname "$0")"
KISSAT=${KISSAT:-kissat}; CADICAL=${CADICAL:-cadical}; DRATTRIM=${DRATTRIM:-drat-trim}
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
OUT=$W/ergebnis.txt; : > "$OUT"
fail=0
say() { echo "$*" | tee -a "$OUT"; }

[ "${NEUREF:-0}" = 1 ] || sha256sum -c SHA256SUMS --quiet || { echo "SHA256 FEHLER"; exit 1; }

# UNSAT mit Kissat, DRAT-Beweis, drat-trim
unsat() {  # $1 Name, $2 CNF
  "$KISSAT" -q "$2" "$W/p.drat" > /dev/null; local r=$?
  local v=NEIN
  if [ $r = 20 ] && "$DRATTRIM" "$2" "$W/p.drat" -t 20000 | grep -q 's VERIFIED'; then v=VERIFIED; fi
  rm -f "$W/p.drat"
  say "$1 kissat=$r drat=$v"
}
# SAT mit Kissat, Zeuge nach $W/$1.out
sat() {  # $1 Name, $2 CNF
  "$KISSAT" -q "$2" > "$W/$1.out"; local r=$?
  say "$1 kissat=$r"
}

say "== 1 Zellen (Satz 1)"
python3 cells.py | tee -a "$OUT"

say "== 2 Zeilen (Satz 5)"
SYM=2 python3 enc_row.py > "$W/r2.cnf"
say "r2 $(head -c 200 "$W/r2.cnf" | grep '^p cnf') md5=$(md5sum < "$W/r2.cnf" | cut -c1-32)"
unsat row_sym2 "$W/r2.cnf"
"$CADICAL" -q "$W/r2.cnf" > /dev/null; say "row_sym2 cadical=$?"
# Profile (5,5,0), (6,3,1), (7,1,2), tau-invariant verteilt (Farben 0,1 fest)
for pr in 17,16,17,17,17,17,16,16,16,16 16,15,17,17,17,17,17,17,16,16 17,16,17,17,17,17,17,17,15,15; do
  SYM=2 python3 enc_row.py $pr > "$W/rp.cnf"
  "$KISSAT" -q "$W/rp.cnf" > /dev/null; say "row_sym2_profil_$pr kissat=$?"
done
SYM=5 python3 enc_row.py > "$W/r5.cnf"
sat row_sym5 "$W/r5.cnf"
SYM=5 python3 check_row.py < "$W/row_sym5.out" | tee -a "$OUT"; say "check_row exit=${PIPESTATUS[0]}"

say "== 3 Symmetrische lokale Modelle (Lemma 6.1)"
UNSATFAELLE="Z5_a0_b0_k0 Z5_a0_b0_k1 Z5_a0_b0_k2 Z5_a0_b1_k0 Z5_a0_b1_k1 Z5_a0_b1_k2 Z5_a0_b2_k0 Z5_a0_b2_k1 Z5_a1_b1_k0 Z5_a1_b1_k1 Z5_a1_b1_k2 Z5_a1_b2_k0 Z2_k0 Z2_k1 Z2_k2 Z2_k3 Z2_k4 ${EXTRA_UNSAT:-}"
{ python3 symcases.py 5; python3 symcases.py 2; python3 symcases.py 2f; python3 symcases.py 5f; } > "$W/faelle.jsonl"
for n in $UNSATFAELLE; do
  SYMSPEC=$(grep "\"$n\"" "$W/faelle.jsonl") python3 enc_local.py dot,k3,ij,freq,symm > "$W/s.cnf"
  unsat "$n" "$W/s.cnf"
done

say "== 4 Teilmodelle"
g++ -O2 -o "$W/vcyc" vcyc.cpp
for p in 5 7; do "$W/vcyc" $p 2>/dev/null | grep SUMME | sed "s/^/vcyc p=$p /" | tee -a "$OUT"; done
python3 enc_vertex.py 7 sym > "$W/v7.cnf"; sat V7 "$W/v7.cnf"
python3 check_small.py V 7 < "$W/V7.out" > /dev/null; say "V7 check=$?"
python3 enc_vertex.py 7 sym,hole > "$W/v7h.cnf"; sat V7H "$W/v7h.cnf"
python3 check_small.py V 7 hole < "$W/V7H.out" > /dev/null; say "V7H check=$?"
python3 enc_derived.py 5 sym > "$W/a5.cnf"; unsat A5 "$W/a5.cnf"
P=5 python3 enc_local.py dot,k3,ij,freq,sym > "$W/l5.cnf"; unsat lokal_p5 "$W/l5.cnf"
P=5 python3 enc_local.py dot,sym > "$W/l5d.cnf"; unsat lokal_p5_dot "$W/l5d.cnf"

say "== 5 Positivkontrollen der Kodierung (MDS-Parameter, ohne Gradbedingung)"
for np in 6 5; do
  P=7 NPTS=$np LOFORCE=0 python3 enc_local.py dot,k3,ij,freq,sym "$W/k.map" > "$W/k.cnf"
  sat kontrolle_n$np "$W/k.cnf"
  python3 dec_local.py "$W/k.map" < "$W/kontrolle_n$np.out" > "$W/k.words"
  P=7 NPTS=$np LOFORCE=0 python3 check_local.py < "$W/k.words" > /dev/null; say "kontrolle_n$np check=$?"
  P=7 NPTS=$np LOFORCE=0 python3 check_local.py --hole < "$W/k.words" | grep '^H' | sed "s/^/kontrolle_n$np /" | tee -a "$OUT"
  # Negativkontrolle: b-Symbol des ersten Worts durch das des zweiten ersetzen
  awk 'NR==2{t=$5} {a[NR]=$0} END{for(i=1;i<=NR;i++){if(i==1){split(a[1],f," ");f[5]=t;o=f[1];for(j=2;j<=8;j++)o=o" "f[j];print o}else print a[i]}}' "$W/k.words" > "$W/k.bad"
  P=7 NPTS=$np LOFORCE=0 python3 check_local.py < "$W/k.bad" > /dev/null; say "kontrolle_n${np}_negativ check=$?"
done
# Mit H wird die Kontrolle bei NPTS=5 unerfuellbar (H gilt nur fuer n = q + 2)
P=7 NPTS=5 LOFORCE=0 python3 enc_local.py dot,k3,ij,freq,hole,sym > "$W/kh.cnf"
unsat kontrolle_n5_hole "$W/kh.cnf"

if [ "${FULL:-0}" = 1 ]; then
  say "== 6 Offene Faelle mit Zeitbudget (Ergebnis 124 = Zeitlimit)"
  for n in Z5_a0_b2_k2 Z5_a1_b2_k1 Z5_a1_b2_k2 Z5_a2_b2_k0 Z5_a2_b2_k1 Z5_a2_b2_k2 Z2_k5 Z2_f3 Z2_f5 Z2_f7 Z2_f9 Z5_f6; do
    SYMSPEC=$(grep "\"$n\"" "$W/faelle.jsonl") python3 enc_local.py dot,k3,ij,freq,symm > "$W/s.cnf"
    timeout ${BUDGET:-600} "$KISSAT" -q "$W/s.cnf" > /dev/null; say "$n kissat=$?"
  done
  python3 enc_local.py dot,k3,ij,freq,sym > "$W/full.cnf"
  timeout 1800 "$KISSAT" -q "$W/full.cnf" > /dev/null; say "lokal_p11 kissat=$?"
fi

if [ "${NEUREF:-0}" = 1 ]; then
  cp "$OUT" reference.txt; echo "reference.txt neu geschrieben"
elif [ "${FULL:-0}" = 1 ]; then
  echo "FULL-Lauf: kein Vergleich mit reference.txt (Zeitlimits)"
else
  diff <(grep -v '^$' reference.txt) "$OUT" && echo "ALLES GLEICH reference.txt" || { echo "ABWEICHUNG von reference.txt"; fail=1; }
fi
exit $fail
