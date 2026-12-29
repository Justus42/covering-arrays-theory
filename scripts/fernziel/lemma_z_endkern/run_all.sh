#!/bin/sh
# Lemma Z, Endkern (Opus): vollstaendige Reproduktion, Vergleich mit ref/.
# MAKEREF=1 schreibt ref/ neu (nur nach Pruefung).
# Standard: p = 7, 11, 13, 17, 19 (etwa 3 min auf 4 Kernen). FULL=1: zusaetzlich p = 23, nur Fall TI (etwa 15 min auf 4 Kernen).
set -e
cd "$(dirname "$0")"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
cc -O2 -o "$T/dd" doppeldreier.c
: > "$T/zaehler.txt"
for p in 7 11 13 17; do
  for m in TT TI; do "$T/dd" $p $m > "$T/sol_${p}_$m.txt" 2>> "$T/zaehler.txt"; done
done
# p = 19, TT in vier Teilbereichen von b2 parallel
"$T/dd" 19 TT 2 5 > "$T/s19a" 2> "$T/z19a" &
"$T/dd" 19 TT 6 9 > "$T/s19b" 2> "$T/z19b" &
"$T/dd" 19 TT 10 13 > "$T/s19c" 2> "$T/z19c" &
"$T/dd" 19 TT 14 18 > "$T/s19d" 2> "$T/z19d" &
wait
cat "$T/s19a" "$T/s19b" "$T/s19c" "$T/s19d" > "$T/sol_19_TT.txt"
cat "$T/z19a" "$T/z19b" "$T/z19c" "$T/z19d" >> "$T/zaehler.txt"
"$T/dd" 19 TI > "$T/sol_19_TI.txt" 2>> "$T/zaehler.txt"
PS="7 11 13 17 19"
if [ "${FULL:-0}" = 1 ]; then
  # p = 23 nur Fall TI (freie Gerade plus Tangente); TT waere 5-18 h
  "$T/dd" 23 TI 2 6 > "$T/s23a" 2> "$T/z23a" &
  "$T/dd" 23 TI 7 11 > "$T/s23b" 2> "$T/z23b" &
  "$T/dd" 23 TI 12 16 > "$T/s23c" 2> "$T/z23c" &
  "$T/dd" 23 TI 17 22 > "$T/s23d" 2> "$T/z23d" &
  wait
  cat "$T/s23a" "$T/s23b" "$T/s23c" "$T/s23d" > "$T/sol_23_TI.txt"
  cat "$T/z23a" "$T/z23b" "$T/z23c" "$T/z23d" >> "$T/zaehler.txt"
  : > "$T/sol_23_TT.txt"
  PS="$PS 23"
fi
: > "$T/analyse.txt"
for p in $PS; do python3 analyse.py $p "$T/sol_${p}_TT.txt" "$T/sol_${p}_TI.txt" --liste >> "$T/analyse.txt"; done
python3 gegenprobe.py "$T" > "$T/gegenprobe.txt"
python3 zgerade.py > "$T/zgerade.txt"
if [ "${MAKEREF:-0}" = 1 ]; then
  mkdir -p ref; sfx=""; [ "${FULL:-0}" = 1 ] && sfx=_full
  for f in zaehler analyse gegenprobe zgerade; do cp "$T/$f.txt" ref/$f$sfx.txt; done
fi
rc=0
for f in zaehler analyse gegenprobe zgerade; do
  r=ref/$f.txt
  [ "${FULL:-0}" = 1 ] && [ -f ref/${f}_full.txt ] && r=ref/${f}_full.txt
  if cmp -s "$T/$f.txt" "$r"; then echo "OK   $f"; else echo "DIFF $f"; rc=1; fi
done
[ $rc = 0 ] && echo "Alle Referenzvergleiche OK." || echo "Referenzvergleich FEHLGESCHLAGEN."
exit $rc
