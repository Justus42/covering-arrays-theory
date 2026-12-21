#!/bin/bash
# run_all.sh -- reproduziert output.txt (Laufzeitangaben werden herausgefiltert).
# Voraussetzungen: gcc, python3 mit numpy und python-sat (pysat >= 1.8, Cadical 1.5.3, Glucose 4).
# Dauer: etwa 10 Minuten auf 1 Kern (davon satz_b_bound.py q = 9 rund 6 Minuten).
set -e
cd "$(dirname "$0")"
ROOT=../../..
TMP=${TMPDIR:-/tmp}/aplus_heben.$$
mkdir -p "$TMP"
strip() { sed -E 's/ \([0-9.]+s\)//'; }
gcc -O2 -o "$TMP/mu" mu.c
echo "== 1. mu(q): mu.c (Dualvektoren) und mu_check.py (Lagrange, andere Informationsmenge)"
for q in 3 5 7 9; do
  "$TMP/mu" $q > "$TMP/mu_$q.txt"; python3 mu_check.py $q > "$TMP/muc_$q.txt"
  grep "mu(" "$TMP/mu_$q.txt"
  if diff <(grep "^  m=" "$TMP/mu_$q.txt") <(grep "^  m=" "$TMP/muc_$q.txt") >/dev/null 2>&1; then echo "  q=$q: Histogramme beider Programme gleich"; else echo "  q=$q: ABWEICHUNG"; fi
done 2>/dev/null || true
echo "== 2. Lemma 1: (C(q+1,4) - mu)(d + r) >= mu (q^4 - q^3), r = 0"
python3 -c "
from math import comb, ceil
for q, mu in ((5,2),(7,5),(9,9)):
    C = comb(q+1,4); D = -(-mu*(q**4-q**3)//(C-mu)); Dot = -(-(q-1)*q**3//C); Dot1 = -(-(q-1)*q**3//(C-1))
    print(f'  q={q}: C={C}, mu={mu}: d >= {D}  (Dot mit 1: {Dot}; mit Einbettung statt exakt: {Dot1})')
"
echo "== 3. Phantome e = 1 / Doppelphantome, Staerke 2 auf 5 Spalten (Reduktion Lemma 3, 4)"
echo "-- Positivkontrollen"
for p in $(python3 patterns.py 3 3); do python3 phantom_grid_sat.py 2 3 3 --pat $p 2>/dev/null | head -1 | strip; done
for p in $(python3 patterns.py 4 3); do python3 phantom_grid_sat.py 2 3 4 --pat $p --double 2>/dev/null | head -1 | strip; done
python3 phantom_grid_sat.py 2 4 7 --pat 0,0 2>/dev/null | head -1 | strip
python3 phantom_words_sat.py 3 3 1 0 2>/dev/null | head -1 | strip
python3 phantom_words_sat.py 3 5 2 0 2>/dev/null | head -1 | strip
echo "-- q = 5, k = 5, beide Programme"
for p in $(python3 patterns.py 5 5); do
  python3 phantom_grid_sat.py 2 5 5 --pat $p 2>/dev/null | head -1 | strip
  python3 phantom_grid_sat.py 2 5 5 --pat $p --double 2>/dev/null | head -1 | strip
  python3 phantom_words_sat.py 5 5 1 $p 2>/dev/null | head -1 | strip
  python3 phantom_words_sat.py 5 5 2 $p 2>/dev/null | head -1 | strip
done
echo "-- q = 5, Staerke 3 direkt auf 5 Spalten (Kontrolle der Reduktion)"
for p in $(python3 patterns.py 5 4); do python3 phantom_grid_sat.py 3 5 5 --pat $p 2>/dev/null | head -1 | strip; done
echo "-- q = 3, Staerke 3 direkt auf 4 Spalten"
for p in $(python3 patterns.py 3 3); do python3 phantom_grid_sat.py 3 4 3 --pat $p 2>/dev/null | head -1 | strip; done
echo "== 4. Phantom mit e = 3 (Konstruktion) und beide Verifier"
gcc -O2 -pthread -o "$TMP/ca_verify" $ROOT/verifiers/ca_verify.c
for q in 3 5 7 9; do
  python3 construct_e3.py $q "$TMP/e3_q$q.txt"
  if [ $q -ge 5 ]; then
    "$TMP/ca_verify" "$TMP/e3_q$q.txt" 3 $q | tail -1
    python3 $ROOT/verifiers/verify_independent.py "$TMP/e3_q$q.txt" 3 $q -n $((q*q*q+3)) -k $((q+1)) | tail -1 | sed -E 's/ \[elapsed.*//'
    sha256sum "$TMP/e3_q$q.txt" | cut -d' ' -f1
  fi
done
echo "== 5. Satz B: Gegenspieler-Rechnung"
python3 satz_b_bound.py 5 7 9
echo "== 6. Kontrolle Segre-Schritt (Satz B, K1/K3) an RS-Daten"
python3 check_satz_b.py "$TMP/raw1.txt" --raw
python3 check_satz_b.py "$TMP/raw2.txt" --raw --lin
rm -rf "$TMP"
